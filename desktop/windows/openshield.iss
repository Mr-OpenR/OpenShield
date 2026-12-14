; OpenShield for Windows - installer (Inno Setup 6). MIT License.
; Uses the official embeddable Python from python.org, whose python.exe / pythonw.exe
; are digitally signed by the Python Software Foundation. No packed or self-extracting
; executable is used, which avoids antivirus false positives.

#define AppVersion GetEnv("OPENSHIELD_VERSION")

[Setup]
AppId={{8F3C2A51-6B4D-4E2A-9A7C-1D5E0B3F7A92}
AppName=OpenShield
AppVersion={#AppVersion}
AppVerName=OpenShield {#AppVersion}
AppPublisher=OpenShield (open source, MIT License)
AppPublisherURL=https://github.com/Mr-OpenR/OpenShield
AppSupportURL=https://github.com/Mr-OpenR/OpenShield/issues
AppUpdatesURL=https://github.com/Mr-OpenR/OpenShield/releases
VersionInfoVersion={#AppVersion}
VersionInfoDescription=OpenShield ad blocker setup
VersionInfoProductName=OpenShield
DefaultDirName={autopf}\OpenShield
DefaultGroupName=OpenShield
DisableProgramGroupPage=yes
PrivilegesRequired=admin
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=..\..\dist
OutputBaseFilename=OpenShield-Windows-Setup
SetupIconFile=..\openshield.ico
UninstallDisplayIcon={app}\openshield.ico
UninstallDisplayName=OpenShield
LicenseFile=..\..\LICENSE
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ChangesEnvironment=yes
CloseApplications=no

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "build\python\*"; DestDir: "{app}\python"; Flags: recursesubdirs ignoreversion
Source: "..\openshield.py"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\blocklist_builtin.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\icon256.png"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\openshield.ico"; DestDir: "{app}"; Flags: ignoreversion
Source: "openshield.cmd"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\..\LICENSE"; DestDir: "{app}"; DestName: "LICENSE.txt"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\OpenShield"; Filename: "{app}\python\pythonw.exe"; Parameters: """{app}\openshield.py"""; WorkingDir: "{app}"; IconFilename: "{app}\openshield.ico"; Comment: "Block ads and trackers on this PC"
Name: "{autodesktop}\OpenShield"; Filename: "{app}\python\pythonw.exe"; Parameters: """{app}\openshield.py"""; WorkingDir: "{app}"; IconFilename: "{app}\openshield.ico"; Tasks: desktopicon

[Registry]
; Lets you type "openshield status" in an administrator terminal.
Root: HKLM; Subkey: "SYSTEM\CurrentControlSet\Control\Session Manager\Environment"; ValueType: expandsz; ValueName: "Path"; ValueData: "{olddata};{app}"; Check: NeedsAddPath(ExpandConstant('{app}'))

[Run]
Filename: "{app}\python\pythonw.exe"; Parameters: """{app}\openshield.py"""; WorkingDir: "{app}"; Description: "Open OpenShield now"; Flags: postinstall nowait skipifsilent runasoriginaluser

[UninstallRun]
; Remove OpenShield's entries from the hosts file and the daily update task.
Filename: "{app}\python\python.exe"; Parameters: """{app}\openshield.py"" disable"; Flags: runhidden waituntilterminated; RunOnceId: "OpenShieldDisable"
Filename: "{app}\python\python.exe"; Parameters: """{app}\openshield.py"" autoupdate off"; Flags: runhidden waituntilterminated; RunOnceId: "OpenShieldAutoOff"

[UninstallDelete]
Type: filesandordirs; Name: "{commonappdata}\OpenShield"
Type: filesandordirs; Name: "{app}\__pycache__"

[Code]
function NeedsAddPath(Dir: string): Boolean;
var
  Paths: string;
begin
  if not RegQueryStringValue(HKLM, 'SYSTEM\CurrentControlSet\Control\Session Manager\Environment', 'Path', Paths) then
  begin
    Result := True;
    exit;
  end;
  Result := Pos(';' + Uppercase(Dir) + ';', ';' + Uppercase(Paths) + ';') = 0;
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  Paths, Dir: string;
  P: Integer;
begin
  if CurUninstallStep = usPostUninstall then
  begin
    Dir := ExpandConstant('{app}');
    if RegQueryStringValue(HKLM, 'SYSTEM\CurrentControlSet\Control\Session Manager\Environment', 'Path', Paths) then
    begin
      P := Pos(';' + Uppercase(Dir), Uppercase(Paths));
      if P > 0 then
      begin
        Delete(Paths, P, Length(Dir) + 1);
        RegWriteExpandStringValue(HKLM, 'SYSTEM\CurrentControlSet\Control\Session Manager\Environment', 'Path', Paths);
      end;
    end;
  end;
end;
