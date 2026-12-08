#!/bin/bash
# CI runner setup: same absolute paths as the dev box (/home/claude/...)
set -e
sudo mkdir -p /home/claude && sudo chown -R $USER /home/claude
R=$GITHUB_WORKSPACE/render
ln -sfn $R/lib /home/claude/lib
mkdir -p /home/claude/assets && ln -sfn $R/fonts /home/claude/assets/fonts
pip -q install bpy pillow numpy
mkdir -p /home/claude/mpfb/data && cd /home/claude/mpfb
[ -f mpfb.zip ] || curl -sL -o mpfb.zip "https://extensions.blender.org/download/sha256:c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad/add-on-mpfb-v2.0.18.zip"
for p in makehuman_system_assets suits01 suits02 hair01 skins01 shoes01 glasses01 shirts01 pants01 hats01; do [ -f $p.zip ] || curl -sL -o $p.zip https://files.makehumancommunity.org/asset_packs/$p/${p}_cc0.zip; (cd data && unzip -qo ../$p.zip); done
python -c "import bpy; bpy.ops.extensions.package_install_files(repo='user_default', filepath='/home/claude/mpfb/mpfb.zip', enable_on_install=True); bpy.ops.wm.save_userpref()" >/dev/null 2>&1
U=$(ls -d $HOME/.config/blender/*/extensions)/.user/user_default/mpfb; mkdir -p $U; rm -rf $U/data; ln -s /home/claude/mpfb/data $U/data
echo SETUP_OK
