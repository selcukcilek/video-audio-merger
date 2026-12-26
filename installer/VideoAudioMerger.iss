; Optional Inno Setup 6 script to compile a single Setup.exe installer.
; Install Inno Setup from https://jrsoftware.org/isinfo.php then run:
;   ISCC.exe installer\VideoAudioMerger.iss

#define MyAppName "Video & Audio Merger"
#define MyAppVersion "2.0.0"
#define MyAppPublisher "Open Source (MIT)"
#define MyAppURL "https://github.com/YOUR_USERNAME/video-audio-merger"
#define MyAppExeName "VideoAudioMerger.exe"

[Setup]
AppId={{8E4C7D2A-9B31-4F6E-A2E1-9D3C7B6A5F42}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
DefaultDirName={localappdata}\Programs\VideoAudioMerger
DefaultGroupName={#MyAppName}
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=VideoAudioMerger-Setup-{#MyAppVersion}
SetupIconFile=..\assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "turkish"; MessagesFile: "compiler:Languages\Turkish.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "..\dist\VideoAudioMerger.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\assets\icon.ico"; DestDir: "{app}\assets"; Flags: ignoreversion
; Uncomment the next line if you want to bundle ffmpeg.exe inside Setup.exe:
; Source: "..\dist\ffmpeg.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; IconFilename: "{app}\assets\icon.ico"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; IconFilename: "{app}\assets\icon.ico"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent
