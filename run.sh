#!/bin/bash
set -e
cd /content
nvidia-smi -L
if [ ! -x /opt/blender/blender ]; then
  wget -q https://download.blender.org/release/Blender5.3/blender-5.3.0-linux-x64.tar.xz -O b.tar.xz
  mkdir -p /opt/blender && tar xf b.tar.xz -C /opt/blender --strip-components=1 && rm b.tar.xz
fi
mkdir -p /home/claude && rm -rf /home/claude/p1 && cp -r /content/kit/p1 /home/claude/p1
B=/opt/blender/blender
cd /home/claude/p1 && $B -b --python-exit-code 1 -P scene_p.py 2>&1 | grep -E "SHOT|Error"
rm -rf /content/frames
$B -b -P /content/kit/render_gpu.py -- ${PCT:-75} ${SPP:-16} 2>&1 | grep -E "GPU |frame |RENDER_DONE|Error:"
cd /content && rm -f p1_frames.zip && zip -q -r -0 p1_frames.zip frames && ls -la p1_frames.zip && echo RUN_DONE
