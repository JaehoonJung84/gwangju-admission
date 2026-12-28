# =============================================================
#  fix-input-lag.ps1 — 마우스 끊김 + 한글 조합 깨짐(ㅌㅏㅇㅣㅍㅣㅇ) 교정
#  반드시 "관리자 권한"으로 실행할 것.
#  되돌리려면: fix-input-lag.ps1 -Revert
# =============================================================
param(
  [switch]$Revert,
  [switch]$SkipDrivers   # 키보드 보안 드라이버는 건드리지 않음
)

$ErrorActionPreference = 'Continue'

# --- 관리자 확인 -------------------------------------------------
$me = New-Object Security.Principal.WindowsPrincipal([Security.Principal.WindowsIdentity]::GetCurrent())
if (-not $me.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
  Write-Host "[중단] 관리자 권한으로 다시 실행하세요." -ForegroundColor Red
  exit 1
}

$Log = Join-Path $PSScriptRoot 'fix-input-lag.log'
function Say($msg, $color = 'Gray') {
  Write-Host $msg -ForegroundColor $color
  Add-Content -Path $Log -Encoding UTF8 -Value ("{0} | {1}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $msg)
}

$want = -not $Revert   # 교정 모드면 절전을 "끈다"(Enable=$false)

Say ("===== {0} 모드 시작 =====" -f $(if ($Revert) { '되돌리기' } else { '교정' })) 'Cyan'

# --- 1) 장치별 USB 절전 해제 ------------------------------------
#  장치 관리자 > 전원 관리 > "전원을 절약하기 위해 컴퓨터가 이 장치를 끌 수 있음"
#  무선 수신기 / USB 허브 / 루트 허브 / USB 컨트롤러 / 랜카드가 대상.
#  USB 대용량 저장 장치(USB 메모리)는 건드리지 않는다.
Say '[1] 장치별 USB 절전 설정' 'Yellow'

$targets = @(
  'USB\\VID_25A7&PID_FA61'        # 무선 키보드·마우스 수신기 (Areson) — 핵심
  'USB\\VID_413C&PID_2110'        # Dell 키보드/마우스
  'USB\\VID_413C&PID_1010'        # Dell USB 허브
  'USB\\ROOT_HUB30'               # USB 3.0 루트 허브
  'PCI\\VEN_8086&DEV_7AE0'        # Intel USB 3.20 컨트롤러
  'PCI\\VEN_10EC&DEV_8168'        # Realtek 랜카드
)

$instances = Get-CimInstance -Namespace root\wmi -ClassName MSPower_DeviceEnable -ErrorAction SilentlyContinue
foreach ($inst in $instances) {
  $name = $inst.InstanceName
  if (-not ($targets | Where-Object { $name -match $_ })) { continue }
  if ($inst.Enable -eq $want) {
    Say ("    = 이미 {0}: {1}" -f $(if ($want) { '절전허용' } else { '절전해제' }), $name)
    continue
  }
  try {
    Set-CimInstance -InputObject $inst -Property @{ Enable = $want } -ErrorAction Stop
    Say ("    > {0}: {1}" -f $(if ($want) { '절전허용으로 되돌림' } else { '절전 해제함' }), $name) 'Green'
  } catch {
    Say ("    ! 실패: {0} ({1})" -f $name, $_.Exception.Message) 'Red'
  }
}

# --- 2) 전원 구성표: USB 선택적 절전 / PCIe 링크 전원 관리 -------
Say '[2] 전원 구성표' 'Yellow'
$scheme = (powercfg /getactivescheme) -replace '.*GUID: ([0-9a-f-]+).*', '$1'

$USB_SUB  = '2a737441-1930-4402-8d77-b2bebba308a3'
$USB_SEL  = '48e6b7a6-50f5-4782-a5d4-53bb8f07e226'
$PCI_SUB  = '501a4d13-42af-4429-9fd1-a8218c268e20'
$PCI_ASPM = 'ee12f906-d277-404b-b6da-e5fa1a576df5'

if ($Revert) {
  powercfg /setacvalueindex $scheme $USB_SUB $USB_SEL 1 ; powercfg /setdcvalueindex $scheme $USB_SUB $USB_SEL 1
  powercfg /setacvalueindex $scheme $PCI_SUB $PCI_ASPM 1
  Say '    > USB 선택적 절전 = 사용 가능, PCIe 링크 전원 관리 = 보통 절전 (원복)' 'Green'
} else {
  powercfg /setacvalueindex $scheme $USB_SUB $USB_SEL 0 ; powercfg /setdcvalueindex $scheme $USB_SUB $USB_SEL 0
  powercfg /setacvalueindex $scheme $PCI_SUB $PCI_ASPM 0
  Say '    > USB 선택적 절전 = 사용 안 함, PCIe 링크 전원 관리 = 해제' 'Green'
}
powercfg /setactive $scheme

# --- 3) 고아 상태 키보드 보안 드라이버 언로드 -------------------
#  TouchEn nxKey(TKRgAc/TKRgFt)는 공공·금융 사이트가 띄우는 키보드 보안 모듈.
#  사용자 프로그램이 다 종료된 뒤에도 커널에 남아 키 입력을 계속 가로챈다.
#  시작 유형이 "수동"이라 내려도 다음에 해당 사이트에서 자동으로 다시 올라온다.
if (-not $Revert -and -not $SkipDrivers) {
  Say '[3] 고아 상태 키보드 보안 드라이버 정리' 'Yellow'

  $raonProc = Get-Process -ErrorAction SilentlyContinue |
              Where-Object { $_.Path -match 'RaonSecure|nxKey|CrossEX' }
  if ($raonProc) {
    Say ('    ! TouchEn 관련 프로그램이 실행 중이라 건너뜀: ' + ($raonProc.Name -join ', ')) 'Red'
  } else {
    foreach ($drv in 'TKRgFt', 'TKRgAc') {
      $svc = Get-Service $drv -ErrorAction SilentlyContinue
      if (-not $svc)                  { Say "    = $drv 없음"; continue }
      if ($svc.Status -ne 'Running')  { Say "    = $drv 이미 내려가 있음"; continue }
      & sc.exe stop $drv | Out-Null
      Start-Sleep -Milliseconds 700
      $now = (Get-Service $drv -ErrorAction SilentlyContinue).Status
      if ($now -eq 'Running') { Say "    ! $drv 언로드 거부됨 (재부팅하면 내려감)" 'Red' }
      else                    { Say "    > $drv 언로드 완료" 'Green' }
    }
  }
} elseif ($SkipDrivers) {
  Say '[3] 드라이버 정리 건너뜀 (-SkipDrivers)' 'DarkGray'
}

# --- 4) 결과 확인 ------------------------------------------------
Say '[4] 확인' 'Yellow'
Get-CimInstance -Namespace root\wmi -ClassName MSPower_DeviceEnable -ErrorAction SilentlyContinue |
  Where-Object { $n = $_.InstanceName; $targets | Where-Object { $n -match $_ } } |
  ForEach-Object { Say ("    절전허용={0}  {1}" -f $_.Enable, $_.InstanceName) }

(powercfg /query SCHEME_CURRENT $USB_SUB $USB_SEL | Select-String '현재') |
  ForEach-Object { Say ('    USB 선택적 절전 ' + $_.ToString().Trim()) }

foreach ($drv in 'TKRgAc', 'TKRgFt', 'AhnRghNt') {
  $s = Get-Service $drv -ErrorAction SilentlyContinue
  if ($s) { Say ("    {0}: {1} / 시작유형 {2}" -f $drv, $s.Status, $s.StartType) }
}

Say '===== 끝 =====' 'Cyan'
Write-Host ''
Write-Host '남은 할 일(직접):' -ForegroundColor Cyan
Write-Host '  · 무선 키보드·마우스 수신기를 USB 3.0 포트에서 빼서' -ForegroundColor White
Write-Host '    USB 2.0 포트(보통 검은색)로 옮길 것. 간섭의 가장 큰 원인.' -ForegroundColor White
Write-Host '  · 마우스/키보드 건전지도 한 번 갈아볼 것.' -ForegroundColor White
