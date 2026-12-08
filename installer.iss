#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppName=TicTacToe
AppVersion={#AppVersion}
DefaultDirName={autopf}\TicTacToe
DefaultGroupName=TicTacToe
OutputDir=installer
OutputBaseFilename=TicTacToe-Setup
Compression=lzma
SolidCompression=yes
PrivilegesRequired=lowest
UninstallDisplayIcon={app}\TicTacToe.exe

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"

[Files]
Source: "dist\TicTacToe.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\TicTacToe"; Filename: "{app}\TicTacToe.exe"
Name: "{autodesktop}\TicTacToe"; Filename: "{app}\TicTacToe.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\TicTacToe.exe"; Description: "Launch TicTacToe"; Flags: nowait postinstall skipifsilent
