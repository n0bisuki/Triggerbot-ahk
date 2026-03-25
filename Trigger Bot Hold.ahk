#NoEnv
#Persistent
#SingleInstance Force ; Automatically replace the running instance
#MaxThreadsPerHotkey 2
#KeyHistory 0
ListLines Off
SetBatchLines, -1
SetKeyDelay, -1, -1
SetMouseDelay, -1
SetDefaultMouseSpeed, 0
SetWinDelay, -1
SetControlDelay, -1
SendMode Input
CoordMode, Pixel, Screen

; Settings
PixelBox := 3                ; Size of the detection area
PixelSens := 35              ; Sensitivity for color matching
PixelColor := 0xA145A3       ; Color to detect
TapTime := 100               ; Time between clicks (in ms)
DelayTime := 0               ; Delay before firing
shotsFired := 0              ; Counter for shots fired

; Main loop
SetTimer, TriggerLoop, 1

TriggerLoop:
if (shotsFired >= 3) {
    shotsFired := 0
    ReloadScript() ; Restart the script after 3 shots
}

; Only shoot when Left Alt is held
if !GetKeyState("LAlt", "P") {
    return
}

; Check excluded keys
if (GetKeyState("A", "P") || GetKeyState("S", "P") || GetKeyState("D", "P") || GetKeyState("F", "P")) {
    return
}

; Perform shooting
PixelSearchAndShoot()
return

PixelSearchAndShoot() {
    global PixelBox, PixelSens, PixelColor, TapTime, DelayTime, shotsFired
    leftbound := A_ScreenWidth / 2 - PixelBox
    rightbound := A_ScreenWidth / 2 + PixelBox
    topbound := A_ScreenHeight / 2 - PixelBox
    bottombound := A_ScreenHeight / 2 + PixelBox
    PixelSearch, FoundX, FoundY, leftbound, topbound, rightbound, bottombound, %PixelColor%, %PixelSens%, Fast RGB
    if !(ErrorLevel) {
        if (!GetKeyState("LButton")) {
            Sleep %DelayTime%
            Click
            Sleep %TapTime%
            shotsFired++
        }
    }
}

ReloadScript() {
    Run, %A_ScriptFullPath%
    ExitApp
}
