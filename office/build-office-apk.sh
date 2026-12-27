#!/bin/sh
set -e
cd "$(dirname "$0")"
ROOT=$HOME/workspace/android-cloud
SDK=$HOME/workspace/apk-toolchain/pack-b/android-sdk
export JAVA_HOME=$HOME/workspace/apk-toolchain/pack-b/jdk17
export PATH=$JAVA_HOME/bin:$PATH
BT=$SDK/build-tools/35.0.1
AJAR=$SDK/platforms/android-35/android.jar
APKTOOL=$HOME/workspace/apk-toolchain/pack-b/tools/apktool_3.0.3.jar
OUT=$ROOT/UOTP-Office.apk
echo "== javac + d8 =="
rm -rf classes dex && mkdir -p classes dex
find src -name '*.java' > /tmp/office-srcs.txt
$JAVA_HOME/bin/javac -encoding UTF-8 -source 8 -target 8 -bootclasspath "$AJAR" -d classes @/tmp/office-srcs.txt
$BT/d8 --lib "$AJAR" --min-api 24 --output dex $(find classes -name '*.class')
mv dex/classes.dex dex/classes2.dex
echo "== apktool =="
$JAVA_HOME/bin/java -jar "$APKTOOL" b decoded -f -o unsigned.apk
python3 - <<'PY'
import zipfile, shutil
shutil.copy("unsigned.apk","injected.apk")
with zipfile.ZipFile("injected.apk","a",zipfile.ZIP_DEFLATED) as z:
    z.write("dex/classes2.dex","classes2.dex")
PY
$BT/zipalign -f -p 4 injected.apk aligned.apk
KS_PASS=$(head -n1 "$ROOT/build/.ks-pass")
$BT/apksigner sign --ks "$ROOT/build/gitdroid2.keystore" --ks-key-alias gitdroid --ks-pass "pass:$KS_PASS" --key-pass "pass:$KS_PASS" --out "$OUT" aligned.apk
unset KS_PASS
$BT/apksigner verify --verbose --print-certs "$OUT" | head -5
$BT/zipalign -c -p 4 "$OUT" && echo "zipalign OK"
$BT/aapt dump badging "$OUT" | head -5
unzip -l "$OUT" | grep -E "classes2.dex|assets/uotx|ic_launcher" | head
python3 - <<'PYEOF'
d=open("dex/classes2.dex","rb").read()
for kw in ["UOTP Office","DOCX 转固定","双指","word/document.xml","排版锁定","删除文件","单击文字页内编辑","单击图片导出","导出图片（原图）","导出为 PDF（单图一页）","分享图片","PDF 提取","设计层恢复","已从 PDF 套恢复","居中对齐","右对齐","已到上限，防闪退","内存不足·已降级","UOTP Office 10.3","按钮精简","SimplifyLogic","PPI创建时定版","不能再改","上传链接已合并到分享菜单","扫描文本与导入图标已去掉","转换为CMYK模式（单向）","转换后只能用CMYK色板","页面背景（合并到字体颜色）","选择页面背景","ButtonAuditLogic","零死按钮","visibleHostH","协议设计导入修复","ProtocolDesignLogic","设计层真渲染","页数完整","ensurePageVisible","panel:fontsize","文档名，单击可编辑改名","保存/导出默认名跟随","renameDocTitle","退出：点开始页","整段连贯编辑光标上下行自由移动","页面滚动上下自由","编辑放大不缩页","空行普通占位不折叠上下行始终可见","面板展开页面下移让位不遮挡正文","已全选全文","全选全文统一编辑","TypstCore","Typst代码排版芯","一键排版生成新页","页固定坐标 IR","未知 Typst 函数","FinalCheckLogic","过夜迭代总验收","PinChainLogic","钉死段链下限","DenseLogic","密集页重叠审计","RoundTripLogic","保存重开坐标指纹","DraftLogic","草稿双份轮换","PerfLogic","位图预算守卫","AdaptiveLogic","手机平板自适应档位","HomeLogic","首页最近文件排序","ExportCheckLogic","导出前完整性预检","InsertGuardLogic","插入落位预检","EditFlowLogic","编辑光标行保持可见","GestureGuardLogic","方向锁定防误触","无框行编辑","删除彻底","不留空盒","LineEditLogic","编辑放大聚焦","FocusLogic","固定坐标钉死","已落位文字不翘钉","PinLogic","无空位拒绝或自动分页","已保存段落坐标冻结","竖向页面流","自动创建下一页","文字移动零重叠","项目符号","项目编号多级","行距","段距","两端对齐","分散对齐","图片绕排样式五种","八点缩放","图片不可拖拽","VerticalFlowLogic","ParagraphLogic","ImageWrapLogic","FlowChainLogic","连通流式文本链","双套哈希校验锁","覆盖改写原 sha256","一键修复重生PDF套","sealPdfSet","integrityJson","HybridLayoutLogic","混合固定式","CommandRegistry","中央命令注册表","DocxBridgeLogic","DOCX 桥接","图片不可拖拽","坐标设定（图片不可拖拽）","图片坐标已钉死","OfficeBridge","postCommand","dispatchWebCommand","webui/index.html","InsertLogic","PageTurnLogic","PageLayoutLogic","ImageLogic","ShapeLogic","LogLogic","无真空位","已拒绝插入不留重叠","已恢复未保存草稿","诊断行已收起","页内面板,不弹窗","表格整组","拖任一格整组移动","页面横向","内容不重排","内容重排","切换模式","模式明示可撤销","叠加绝不排斥","旧元素无标记默认排斥","文本单独一层","ModeLogic","OrientLogic","TextLogic","NoteLogic","批注去重","新建批注","全界面按钮审计","TableLogic","表格网格","完整网格线","旧表格一键补网格","表头底色","边框颜色","封存只读是密码层","定死","BookmarkLogic","书签丝带","定位到所在页","书签名最多三个字","竖排逐字","燕尾","WrapLogic","零重叠","排斥模式","叠加模式","下层衬文字","上层压文字","形状透明度","空行","仍有","GestureLogic","手势统一指向中央","弹窗统一指向中央","错误提示统一指向中央","消息线程安全","ods_editor","HistoryLogic","开源办公参考优化","历史/防抖统一指向中央","重复撤销步不再记","canvas-editor","逻辑中央化","CoreLogic","已自由移动","排斥模式","自由移动","文字自动让开","段文字已绕排让开，零重叠","零重叠","整组可拖动","textbox:","note:","table:","上标三选项","在上标正下面","① 数字标记","② 文字上标组合","③ 整段上标","词语","自动编号 1–99","一段文字成为另一段文字的上标","贴到选中段右上角","把本段变成别段的上标","supertext:","已添加数字标记","文字上标组合完成","整段上标已","上标数字标记已到 99 上限","UotxARGB","自由移动","已自由移动","360° 拖到位置松手","代码编辑","保存代码","代码已保存","只读预览不能保存","排版锁定不拦","文字自动让开","段文字已绕排让开，零重叠","已自由移动","字号参数","应用字号","范围 6–72pt","盒高已适配防截断","当前 ","上标已","长按四选项","编辑文字","定死文字","解锁文字","移动文字","删除文字","在文字左上角","移动文字中","已移动文字","已取消移动文字","长按文字出四选项","双击拖动移动文字","已双击拖动移动文字","双击拖动移动文字中","已双击：按住拖动移动文字","长按图片直接解锁","图片已定死在文件内","导出文件名可改、位置可选","单击文字页内编辑","边打字边生效","文字颜色 ARGB色板（单色板）","文字颜色 CMYK色板（已转换，只能用CMYK色板）","转换为CMYK模式（单向）","cmyk-","字体（页内点选，不弹窗）","设计（页内点选，不弹窗）","页内格式面板已打开","完成编辑","|fmt:","请选择存放位置（文件夹）","下一步 · 选位置","本地保存（选位置）","导出到…（选位置）","已导出到所选位置","已保存到所选位置","已取消导出，未保存任何文件","lastExportUri","导出文件名可以改，改完点","导出文件名可以改","导出文件名 · ","文件名不能为空","后缀 .","只改导出文件名，不改文档标题","先确认导出文件名","formatVersion","1.3","xmlElements","FormatVersion","高清","ppi渲染中","零光栅","文字矢量","导出 OFD（ZIP+XML矢量）","OFD导入(ZIP+XML矢量)","XML参考层恢复","PDF 转 UOTX / UOTX/X（零光栅矢量）","批注已新建","移动请到审阅一键解锁","已拦截异常·防崩","主线程连续异常","绘制","触摸","已导入整包 ZIP：全部 ","个文件进 Office","点代码文件可预览","导入整包 ZIP（全部文件）","整包 ZIP（全部文件进 Office，代码可预览）","导入此 ZIP 全部文件","代码","预览 · ","代码编辑：直接打字改代码","暂无此类预览，不假装能打开","ZIP 里没有文件","插入形状","分页符","页眉页脚","书签","页边距","纸张方向","纸张大小","分栏","页面背景","shape:","link:","bookmark:","attach:","footnote:","pagebg:","按内容魔数识别","魔数识别为文档","暂无此类预览","页面设置（页内拖调，不弹窗）","拖外框边改宽高","应用页面设置","限度：宽/高 50–500mm","renderPpi","厘米","上标已","上标数字标记","supermark:","s=super","UotxSuperscript"]:
    assert kw.encode() in d, "CHECK FAIL missing "+kw
assert "UOTP Office 10.2".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 10.1".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 10.0".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 9.9".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 8.7".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 8.8".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 8.9".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 9.0".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 9.1".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 9.2".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 9.3".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 9.4".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 9.5".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 9.6".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 9.7".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 9.8".encode() not in d, "CHECK FAIL old version remains"
assert "UOTX Office".encode() not in d, "CHECK FAIL old name remains"
assert "编辑文字（排版锁定".encode() not in d, "CHECK FAIL popup edit dialog remains"
assert "双击编辑".encode() not in d, "CHECK FAIL double-tap edit remains"
assert "定死在文件内（不可编辑）".encode() not in d, "CHECK FAIL long-press menu lock item remains"
assert "长按直接定死".encode() not in d, "CHECK FAIL long-press direct lock remains"
assert "再长按直接解锁".encode() not in d, "CHECK FAIL long-press direct unlock remains"
assert "UOTP Office 6.9".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 7.0".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 7.1".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 8.6".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 8.5".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 8.4".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 8.3".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 8.2".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 8.1".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 8.0".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 7.9".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 7.8".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 7.7".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 7.6".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 7.5".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 7.4".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 7.3".encode() not in d, "CHECK FAIL old version remains"
assert "UOTP Office 7.2".encode() not in d, "CHECK FAIL old version remains"
assert "文字（已定死在文件内）".encode() not in d, "CHECK FAIL long-press text menu remains"
for kw in ["UOTX 1.5（体积小）","UOTX/X 1.5（推荐）","选择导出分支","上次选择","点下面一个就行","branch","branchDesignation","xmlElements","WEIF 10031-1","10031-3","UOTP/X","12007-3","12007-9","导出 .micb 加密包（12007-9","分片 .part（12007-3","WEIF 10031-3","12007-3","12007-9",]:
    assert kw.encode() in d, "CHECK FAIL missing "+kw
import zipfile, hashlib
z=zipfile.ZipFile("/home/hatch/workspace/android-cloud/UOTP-Office.apk")
names=z.namelist()
assert not any(n.startswith("assets/protocol/") for n in names), "CHECK FAIL protocol assets remain"
print("protocol assets removed")
print("CHECK PASS: classes2 + UOTP Office + DOCX + pinch + delete-file + tap-edit + tap-image-export")
PYEOF
ls -l "$OUT"; sha256sum "$OUT"
