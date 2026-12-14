; Stillgate for Windows - installer (Inno Setup 6). MIT License.
; Uses the official embeddable Python from python.org, whose python.exe / pythonw.exe
; are digitally signed by the Python Software Foundation. No packed or self-extracting
; executable is used, which avoids antivirus false positives.

#define AppVersion GetEnv("STILLGATE_VERSION")

[Setup]
AppId={{4111E4E4-DD57-4964-B817-0E1E3CE3752C}
AppName=Stillgate
AppVersion={#AppVersion}
AppVerName=Stillgate {#AppVersion}
AppPublisher=Stillgate (open source, MIT License)
AppPublisherURL=https://github.com/Mr-OpenR/Stillgate
AppSupportURL=https://github.com/Mr-OpenR/Stillgate/issues
AppUpdatesURL=https://github.com/Mr-OpenR/Stillgate/releases
VersionInfoVersion={#AppVersion}
VersionInfoDescription=Stillgate ad blocker setup
VersionInfoProductName=Stillgate
DefaultDirName={autopf}\Stillgate
DefaultGroupName=Stillgate
DisableProgramGroupPage=yes
PrivilegesRequired=admin
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=..\..\dist
OutputBaseFilename=Stillgate-{#AppVersion}-Windows-Setup
SetupIconFile=..\stillgate.ico
UninstallDisplayIcon={app}\stillgate.ico
UninstallDisplayName=Stillgate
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
Source: "..\stillgate.py"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\blocklist_builtin.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\icon256.png"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\stillgate.ico"; DestDir: "{app}"; Flags: ignoreversion
Source: "stillgate.cmd"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\..\LICENSE"; DestDir: "{app}"; DestName: "LICENSE.txt"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\Stillgate"; Filename: "{app}\python\pythonw.exe"; Parameters: """{app}\stillgate.py"""; WorkingDir: "{app}"; IconFilename: "{app}\stillgate.ico"; Comment: "Block ads and trackers on this PC"
Name: "{autodesktop}\Stillgate"; Filename: "{app}\python\pythonw.exe"; Parameters: """{app}\stillgate.py"""; WorkingDir: "{app}"; IconFilename: "{app}\stillgate.ico"; Tasks: desktopicon

[Registry]
; Lets you type "stillgate status" in an administrator terminal.
Root: HKLM; Subkey: "SYSTEM\CurrentControlSet\Control\Session Manager\Environment"; ValueType: expandsz; ValueName: "Path"; ValueData: "{olddata};{app}"; Check: NeedsAddPath(ExpandConstant('{app}'))

[Run]
Filename: "{app}\python\pythonw.exe"; Parameters: """{app}\stillgate.py"""; WorkingDir: "{app}"; Description: "Open Stillgate now"; Flags: postinstall nowait skipifsilent runasoriginaluser

[UninstallRun]
; Remove Stillgate's entries from the hosts file and the daily update task.
Filename: "{app}\python\python.exe"; Parameters: """{app}\stillgate.py"" disable"; Flags: runhidden waituntilterminated; RunOnceId: "StillgateDisable"
Filename: "{app}\python\python.exe"; Parameters: """{app}\stillgate.py"" autoupdate off"; Flags: runhidden waituntilterminated; RunOnceId: "StillgateAutoOff"

[UninstallDelete]
Type: filesandordirs; Name: "{commonappdata}\Stillgate"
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
