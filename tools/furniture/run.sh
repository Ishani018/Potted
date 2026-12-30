#!/bin/zsh
cd /private/tmp/claude-501/s/121676348360/scratchpad/fu
nice -n 5 /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -t ${5:-5} -P render.py -- $1 $2 $3 $4 2>&1 | grep -E "DONE|Error|error|Traceback|line " 
