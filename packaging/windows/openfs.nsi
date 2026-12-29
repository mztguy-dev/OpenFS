; The installer. It asks whether OpenFS is for this user only or for everyone.
; Made by packaging/build.sh, which gives VERSION, FILES and OUTPUT.
Unicode true
SetCompressor /SOLID lzma
Name "OpenFS ${VERSION}"
OutFile "${OUTPUT}"

!define MULTIUSER_EXECUTIONLEVEL Highest
!define MULTIUSER_MUI
!define MULTIUSER_INSTALLMODE_COMMANDLINE
!define MULTIUSER_USE_PROGRAMFILES64
!define MULTIUSER_INSTALLMODE_INSTDIR "OpenFS"
!define MULTIUSER_INSTALLMODE_DEFAULT_CURRENTUSER
!define UNINSTALL "Software\Microsoft\Windows\CurrentVersion\Uninstall\OpenFS"
!define MULTIUSER_INSTALLMODE_INSTDIR_REGISTRY_KEY "Software\OpenFS"
!define MULTIUSER_INSTALLMODE_INSTDIR_REGISTRY_VALUENAME "Folder"
!define MULTIUSER_INSTALLMODE_DEFAULT_REGISTRY_KEY "Software\OpenFS"
!define MULTIUSER_INSTALLMODE_DEFAULT_REGISTRY_VALUENAME "Folder"
!include MultiUser.nsh
!include MUI2.nsh
!include x64.nsh
!include FileFunc.nsh

!define MUI_ICON "openfs.ico"
!define MUI_UNICON "openfs.ico"
!define MUI_ABORTWARNING
!define MUI_FINISHPAGE_RUN "$INSTDIR\openfs-launcher.exe"
!define MUI_FINISHPAGE_RUN_TEXT "Start the OpenFS launcher"

!insertmacro MUI_PAGE_WELCOME
!insertmacro MULTIUSER_PAGE_INSTALLMODE
!insertmacro MUI_PAGE_COMPONENTS
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "English"
!insertmacro MUI_LANGUAGE "Spanish"

VIProductVersion "${VERSION}.0"
VIAddVersionKey /LANG=1033 "ProductName" "OpenFS"
VIAddVersionKey /LANG=1033 "FileDescription" "OpenFS installer"
VIAddVersionKey /LANG=1033 "FileVersion" "${VERSION}"
VIAddVersionKey /LANG=1033 "ProductVersion" "${VERSION}"
VIAddVersionKey /LANG=1033 "LegalCopyright" ""

Section "OpenFS" Main
  SectionIn RO
  SetOutPath "$INSTDIR"
  ; What an older version left behind.
  RMDir /r "$INSTDIR\assets"
  File "${FILES}/openfs.exe"
  File "${FILES}/openfs-launcher.exe"
  File "${FILES}/README.txt"
  File /r "${FILES}/assets"
  WriteUninstaller "$INSTDIR\uninstall.exe"
  CreateShortcut "$SMPROGRAMS\OpenFS.lnk" "$INSTDIR\openfs-launcher.exe"

  WriteRegStr SHCTX "Software\OpenFS" "Folder" "$INSTDIR"
  WriteRegStr SHCTX "${UNINSTALL}" "DisplayName" "OpenFS"
  WriteRegStr SHCTX "${UNINSTALL}" "DisplayVersion" "${VERSION}"
  WriteRegStr SHCTX "${UNINSTALL}" "Publisher" "OpenFS"
  WriteRegStr SHCTX "${UNINSTALL}" "DisplayIcon" "$INSTDIR\openfs-launcher.exe"
  WriteRegStr SHCTX "${UNINSTALL}" "InstallLocation" "$INSTDIR"
  WriteRegStr SHCTX "${UNINSTALL}" "UninstallString" '"$INSTDIR\uninstall.exe" /$MultiUser.InstallMode'
  WriteRegStr SHCTX "${UNINSTALL}" "QuietUninstallString" '"$INSTDIR\uninstall.exe" /$MultiUser.InstallMode /S'
  WriteRegDWORD SHCTX "${UNINSTALL}" "NoModify" 1
  WriteRegDWORD SHCTX "${UNINSTALL}" "NoRepair" 1
  ${GetSize} "$INSTDIR" "/S=0K" $0 $1 $2
  IntFmt $0 "0x%08X" $0
  WriteRegDWORD SHCTX "${UNINSTALL}" "EstimatedSize" "$0"
SectionEnd

Section "Shortcut on the desktop" Desktop
  CreateShortcut "$DESKTOP\OpenFS.lnk" "$INSTDIR\openfs-launcher.exe"
SectionEnd

!insertmacro MUI_FUNCTION_DESCRIPTION_BEGIN
  !insertmacro MUI_DESCRIPTION_TEXT ${Main} "The launcher, the simulator and what they need."
  !insertmacro MUI_DESCRIPTION_TEXT ${Desktop} "Starts the launcher."
!insertmacro MUI_FUNCTION_DESCRIPTION_END

Function .onInit
  ${IfNot} ${RunningX64}
    MessageBox MB_ICONSTOP "OpenFS needs a 64-bit Windows." /SD IDOK
    Abort
  ${EndIf}
  SetRegView 64
  !insertmacro MULTIUSER_INIT
FunctionEnd

Function un.onInit
  SetRegView 64
  !insertmacro MULTIUSER_UNINIT
FunctionEnd

; Settings and compressed aircraft in %APPDATA%\OpenFS stay.
Section "Uninstall"
  Delete "$INSTDIR\openfs.exe"
  Delete "$INSTDIR\openfs-launcher.exe"
  Delete "$INSTDIR\README.txt"
  RMDir /r "$INSTDIR\assets"
  Delete "$INSTDIR\uninstall.exe"
  RMDir "$INSTDIR"
  Delete "$SMPROGRAMS\OpenFS.lnk"
  Delete "$DESKTOP\OpenFS.lnk"
  DeleteRegKey SHCTX "${UNINSTALL}"
  DeleteRegKey SHCTX "Software\OpenFS"
SectionEnd
