def ahk_code(PixelBox, PixelSens, PixelColor, TapTime, HoldKey, DelayTime):
    """Generate the AHK code with the given settings."""
    return f"""
    #NoEnv
    #Persistent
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

    ; Define default values
    PixelBox := "{PixelBox}"
    PixelSens := "{PixelSens}"
    PixelColor := "{PixelColor}"  ; Default color: white
    TapTime := "{TapTime}"
    HoldKey := "{HoldKey}"
    DelayTime := "{DelayTime}"

    Gui, +OwnDialogs
    Gui, +AlwaysOnTop
    Gui, Font, s10 cWhite, Verdana-bold
    Gui, Color, Red
    Gui, Add, Tab2, w530 h260, Main|Color|Help
    Gui, Font, s10 cWhite, Verdana-bold
    Gui, Tab, Main,
    Gui, Add, Picture, x20 y30 w398 h230, ./assets/Waifu_Image.png 
    Gui, Add, GroupBox, x20 y30 w398 h230,StrikerGG™ Triggerbot 
    Gui, Add, Text, x300 y47, Select Mode:
    Gui, Add, Button, x300 y65 w110 h25 gStayon, Constant
    Gui, Add, Button, x300 y95 w110 h25 gHoldMode, Hold Mode
    Gui, Add, Button, x300 y125 w110 h25 gOffLoop, Turn Off
    Gui, Add, Button, x300 y155 w110 h25 gTerminate, Exit Trigger Bot
    Gui, Font, s10 cGray, Verdana-bold
    Gui, Color, Black 

    leftbound := A_ScreenWidth / 2 - PixelBox
    rightbound := A_ScreenWidth / 2 + PixelBox
    topbound := A_ScreenHeight / 2 - PixelBox
    bottombound := A_ScreenHeight / 2 + PixelBox
    Gui, Add, Text, cWhite x30 y230, #Click F11 TO TURN ON/OFF BUNNY HOP

    Gui, Add, Text, cWhite x30 y50, Pixel FOV:
    Gui, Add, Text, cWhite x150 y50 vPixelBox, %PixelBox%

    Gui, Add, Text, cWhite x30 y80, Pixel Sensitivity:
    Gui, Add, Text, cWhite x150 y80 vPixelSens, %PixelSens%

    Gui, Add, Text, cWhite x30 y110, Enemy Color:
    Gui, Add, Text, cWhite x150 y110 vPixelColor, %PixelColor%
    
    Gui, Add, Text, cWhite x30 y140, Tap Time (ms):
    Gui, Add, Text, cWhite x150 y140 vTapTime, %TapTime%

    Gui, Add, Text, cWhite x30 y170, Hold Key:
    Gui, Add, Text, cWhite x150 y170 vHoldKey, %HoldKey%

    Gui, Add, Text, cWhite x30  y200, DelayTime:
    Gui, Add, Text, cWhite x150 y200 vDelayTime, %DelayTime% 

    Gui, Add, Text, cWhite x300 y200 w120 vStatus, Status:      
    
    Gui, Tab, Color,
    Gui, Add, Picture, x20 y30 w398 h230, ./assets/Waifu_Image.png 
    Gui, Add, Text, cYellow x20 y50, Yellow Enemy Outline color =  0xFEFE40
    Gui, Add, Text, cPurple x20 y80, Purple Enemy Outline color =  0xA145A3
    Gui, Add, Text, cRed x20 y110, Red Enemy Outline color =  0xB82C29

    Gui, Tab, Help, 
    Gui, Add, Picture, x20 y30 w398 h230, ./assets/Waifu_Image.png 
    Gui, Add, Text, cWhite x20 y50, https://discord.gg/valoxity-823785341201940500
    Gui, Add, Text, cWhite x20 y80, Make sure RAW input buffer is off ingame settings
    Gui, Add, Text, cWhite x20 y110, Best configs are in our config channel in our discord.
    Gui, Add, Text, cWhite x20 y110, Press dot (.) to toggle this window.
    Gui, Add, Text, cWhite x20 y140, https://discord.gg/valoxity-823785341201940500

    Gui, Show, w420 h240, GUI
    WinSet, Style, -0xC00000, GUI
    F11:: Hotkey, *~$Space, Toggle
    *~$Space::
    Sleep 1
    Loop
    {{
        GetKeyState, SpaceState, Space, P
        If SpaceState = U
            break
        Sleep 1
        Send, {{Blind}}{{Space}}
    }}
    Return

    Stayon:
    SoundBeep, 300, 200
    GuiControl,, Status, Status: Constant Mode
    SetTimer, loop2, off
    SetTimer, loop1, 1
    return

    HoldMode:
    SoundBeep, 300, 200
    GuiControl,, Status, Status: Hold Mode
    SetTimer, loop1, off
    SetTimer, loop2, 1
    return

    OffLoop:
    SoundBeep, 300, 200
    GuiControl,, Status, Status: Turned Off
    SetTimer, loop1, off
    SetTimer, loop2, off
    return

    Terminate:
    SoundBeep, 200, 200
    SoundBeep, 100, 200
    Sleep 400
    ExitApp

    ApplySettings:
    Gui, Submit, NoHide
    return

    loop1:
    PixelSearch()
    return

    loop2:
    If GetKeyState(HoldKey, "P") {{
        PixelSearch()
    }}
    return

    #if toggle
    *~$LButton::
    sleep 1
    While GetKeyState("LButton", "P") {{
        Click
        sleep 1
    }}
    return

    #if
    PixelSearch() {{
        global PixelBox, PixelSens, PixelColor, TapTime, DelayTime
        leftbound := A_ScreenWidth / 2 - PixelBox
        rightbound := A_ScreenWidth / 2 + PixelBox
        topbound := A_ScreenHeight / 2 - PixelBox
        bottombound := A_ScreenHeight / 2 + PixelBox
        PixelSearch, FoundX, FoundY, leftbound, topbound, rightbound, bottombound, %PixelColor%, %PixelSens%, Fast RGB
        if !(ErrorLevel) {{
            if (!GetKeyState("LButton")) {{
                Sleep %DelayTime%
                Click
                Sleep %TapTime%
            }}
        }}
    }}

    .::
    if (GuiVisible := !GuiVisible)
        Gui, Show
    else
        Gui, Hide
    return
    """
