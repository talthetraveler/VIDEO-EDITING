' Runs frameio-schedule-watch.mjs --apply with no console window.
' Started every 10 minutes by Windows Task Scheduler ("Frame.io schedule watch").
Set sh = CreateObject("WScript.Shell")
sh.CurrentDirectory = "C:\Users\taldo\Downloads\videos to edit"
sh.Run """C:\Program Files\nodejs\node.exe"" ""C:\Users\taldo\Downloads\videos to edit\system\scripts\frameio-schedule-watch.mjs"" --apply", 0, False
