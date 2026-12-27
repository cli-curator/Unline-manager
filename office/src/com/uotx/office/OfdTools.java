package com.uotx.office;
import java.io.*;
import java.util.*;
import java.util.regex.*;
import java.util.zip.*;

/** UOTX/X 1.3:XML元素正式入包(5.4 OFD ZIP+XML参考加入XPS底,UOTX/X包内并列XML层;UOTX 1.3 无XML分支不写本层
 *  (uotx/document.xml + uotx/PublicRes.xml,TextObject/ImageObject固定坐标),
 *  与IR(document.fb)同源;另支持.ofd导入/导出。文字全程矢量,零光栅化。
 *  OFD坐标单位mm,IR单位1/100mm;字号OFD为mm,IR为pt*10。 */
final class OfdTools {
    static String lastStats="";
    static String esc(String t){ return (t==null?"":t).replace("&","&amp;")
        .replace("<","&lt;").replace(">","&gt;").replace("\"","&quot;"); }
    static String unesc(String t){ return t.replace("&lt;","<").replace("&gt;",">")
        .replace("&quot;","\"").replace("&apos;","'").replace("&amp;","&"); }
    static String mm(int units){ return String.format(Locale.US,"%.2f",units/100.0); }
    static String boundary(OfficeDual.Box b){
        return mm(b.x)+" "+mm(b.y)+" "+mm(b.w)+" "+mm(b.h); }
    static Map<String,Integer> mediaIds(OfficeDual.Doc doc){
        Map<String,Integer> ids=new LinkedHashMap<String,Integer>(); int id=100;
        for(OfficeDual.Page pg:doc.pages)for(OfficeDual.Box b:pg.boxes)
            if(b.kind==1&&b.ref!=null&&b.ref.length()>0&&!ids.containsKey(b.ref))
                ids.put(b.ref,id++);
        return ids; }
    static String publicResXml(OfficeDual.Doc doc,String resPrefix){
        StringBuilder sb=new StringBuilder();
        sb.append("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n")
          .append("<ofd:Res xmlns:ofd=\"http://www.ofdspec.org/2016\" Format=\"UOTX/X\" FormatVersion=\"1.5\" BaseLoc=\"")
          .append(esc(resPrefix)).append("\">\n<ofd:Fonts>\n")
          .append("<ofd:Font ID=\"1\" FontName=\"").append(esc(doc.fontFamily))
          .append("\" FamilyName=\"Noto Sans CJK SC\"/>\n</ofd:Fonts>\n<ofd:MultiMedias>\n");
        for(Map.Entry<String,Integer> e:mediaIds(doc).entrySet()){
            String fn=e.getKey().substring(e.getKey().lastIndexOf('/')+1);
            sb.append("<ofd:MultiMedia ID=\"").append(e.getValue())
              .append("\" Type=\"Image\"><ofd:MediaFile>").append(esc(fn))
              .append("</ofd:MediaFile></ofd:MultiMedia>\n"); }
        sb.append("</ofd:MultiMedias>\n</ofd:Res>\n");
        return sb.toString(); }

    static boolean isTableCell(OfficeDual.Box b){ return b!=null&&b.kind!=1
        &&CoreLogic.isRef(OfficeDual.refBase(b),CoreLogic.RK_TABLE); }
    static boolean isBookmark(OfficeDual.Box b){ return b!=null&&b.kind!=1
        &&CoreLogic.isRef(OfficeDual.refBase(b),CoreLogic.RK_BOOKMARK); }
    static String rgbAttr(String cmykStr){
        float[] k=ColorLogic.parseCmyk(cmykStr);
        int col=k!=null?ColorLogic.cmykToArgb(k):0xFF4D4D4D;
        return ((col>>16)&255)+" "+((col>>8)&255)+" "+(col&255); }
    /** 7.7 XML层登记:表格网格线+表头底色+书签丝带以 PathObject 矢量登记,
     *  与 IR 同源;导入时 PathObject 不映射(网格/丝带由单元格/书签盒子再生)。 */
    static String gridRibbonXml(OfficeDual.Page pg,int oidStart){
        StringBuilder sb=new StringBuilder(); int oid=oidStart;
        Map<String,List<OfficeDual.Box>> groups=
            new LinkedHashMap<String,List<OfficeDual.Box>>();
        List<OfficeDual.Box> marks=new ArrayList<OfficeDual.Box>();
        for(OfficeDual.Box b:pg.boxes){
            if(isTableCell(b)&&(b.style&16)==0){
                String g=TableLogic.groupOf(OfficeDual.refBase(b));
                List<OfficeDual.Box> l=groups.get(g);
                if(l==null){ l=new ArrayList<OfficeDual.Box>(); groups.put(g,l); }
                l.add(b); }
            if(isBookmark(b)&&(b.style&16)==0)marks.add(b); }
        for(List<OfficeDual.Box> cells:groups.values()){
            TableLogic.Style st=null;
            for(OfficeDual.Box c:cells){ String g=OfficeDual.fmtVal(c,"g");
                if(g.length()>0){ st=TableLogic.parse(g); break; } }
            if(st==null)st=TableLogic.defaultStyle(); // 旧组表格默认补网格
            if(!st.on)continue;
            int[][] rects=new int[cells.size()][6];
            int x0=Integer.MAX_VALUE,y0=Integer.MAX_VALUE,x1=0,y1=0;
            for(int i=0;i<cells.size();i++){ OfficeDual.Box c=cells.get(i);
                rects[i]=new int[]{c.x,c.y,c.w,c.h,
                    TableLogic.rowOf(OfficeDual.refBase(c)),
                    TableLogic.colOf(OfficeDual.refBase(c))};
                x0=Math.min(x0,c.x); y0=Math.min(y0,c.y);
                x1=Math.max(x1,c.x+c.w); y1=Math.max(y1,c.y+c.h); }
            if(st.header){ int[] hr=TableLogic.headerRect(rects);
                if(hr!=null)sb.append("<ofd:PathObject ID=\"").append(oid++)
                    .append("\" Boundary=\"").append(mm(hr[0])).append(' ').append(mm(hr[1]))
                    .append(' ').append(mm(hr[2])).append(' ').append(mm(hr[3]))
                    .append("\" FillColor=\"").append(rgbAttr(st.headerColor))
                    .append("\" UotxTableHeader=\"true\"><ofd:AbbreviatedData>M 0 0 L ")
                    .append(mm(hr[2])).append(" 0 L ").append(mm(hr[2])).append(' ')
                    .append(mm(hr[3])).append(" L 0 ").append(mm(hr[3]))
                    .append(" Z</ofd:AbbreviatedData></ofd:PathObject>\n"); }
            StringBuilder data=new StringBuilder();
            for(int[] seg:TableLogic.segments(rects,st))
                data.append("M ").append(mm(seg[0]-x0)).append(' ').append(mm(seg[1]-y0))
                    .append(" L ").append(mm(seg[2]-x0)).append(' ').append(mm(seg[3]-y0))
                    .append(' ');
            float[] bk=ColorLogic.parseCmyk(st.color);
            sb.append("<ofd:PathObject ID=\"").append(oid++)
              .append("\" Boundary=\"").append(mm(x0)).append(' ').append(mm(y0)).append(' ')
              .append(mm(x1-x0)).append(' ').append(mm(y1-y0))
              .append("\" StrokeColor=\"").append(rgbAttr(st.color))
              .append("\" LineWidth=\"").append(mm(st.width))
              .append("\" UotxTableGrid=\"").append(esc(st.format()))
              .append("\" UotxCMYK=\"").append(esc(st.color.substring(5)))
              .append("\" UotxARGB=\"")
              .append(bk!=null?ColorLogic.formatArgb(ColorLogic.cmykToArgb(bk)):"")
              .append("\"><ofd:AbbreviatedData>").append(data.toString().trim())
              .append("</ofd:AbbreviatedData></ofd:PathObject>\n"); }
        for(int i=0;i<marks.size();i++){
            OfficeDual.Box b=marks.get(i);
            int[] r=BookmarkLogic.slot(pg.w,i,marks.size());
            int[][] poly=BookmarkLogic.polygon(r);
            float[] k=OfficeDual.fmtCmykAny(b);
            String colStr=k!=null?ColorLogic.formatCmyk(k):BookmarkLogic.DEFAULT_COLOR;
            String name=BookmarkLogic.nameOf(OfficeDual.refBase(b));
            StringBuilder data=new StringBuilder();
            for(int j=0;j<poly.length;j++)
                data.append(j==0?"M ":"L ").append(mm(poly[j][0]-r[0])).append(' ')
                    .append(mm(poly[j][1]-r[1])).append(' ');
            sb.append("<ofd:PathObject ID=\"").append(oid++)
              .append("\" Boundary=\"").append(mm(r[0])).append(' ').append(mm(r[1]))
              .append(' ').append(mm(r[2])).append(' ').append(mm(r[3]))
              .append("\" FillColor=\"").append(rgbAttr(colStr))
              .append("\" UotxBookmarkRibbon=\"").append(esc(name))
              .append("\" UotxCMYK=\"").append(esc(colStr.substring(5)))
              .append("\" UotxARGB=\"")
              .append(ColorLogic.formatArgb(ColorLogic.cmykToArgb(
                  ColorLogic.parseCmyk(colStr))))
              .append("\"><ofd:AbbreviatedData>").append(data.toString().trim())
              .append("Z</ofd:AbbreviatedData></ofd:PathObject>\n"); }
        return sb.toString(); }
    static String pageContentXml(OfficeDual.Doc doc,OfficeDual.Page pg,
            Map<String,Integer> ids,boolean withArea){
        StringBuilder sb=new StringBuilder();
        if(withArea)sb.append("<ofd:Area><ofd:PhysicalBox>0 0 ").append(mm(pg.w))
            .append(' ').append(mm(pg.h)).append("</ofd:PhysicalBox></ofd:Area>\n");
        sb.append("<ofd:Content><ofd:Layer ID=\"1\">\n");
        int oid=1;
        for(OfficeDual.Box b:pg.boxes){
            if(b.kind==1){ Integer rid=ids.get(b.ref);
                sb.append("<ofd:ImageObject ID=\"").append(oid++)
                  .append("\" Boundary=\"").append(boundary(b)).append('"');
                if(rid!=null)sb.append(" ResourceID=\"").append(rid).append('"');
                if((b.style&16)!=0)sb.append(" Visible=\"false\"");
                sb.append("/>\n"); continue; }
            if((b.text==null||b.text.length()==0)&&!isTableCell(b))continue; // 空单元格也登记网格
            double sizeMm=(b.font/10.0)*25.4/72.0;
            sb.append("<ofd:TextObject ID=\"").append(oid++)
              .append("\" Boundary=\"").append(boundary(b))
              .append("\" Font=\"1\" Size=\"").append(String.format(Locale.US,"%.3f",sizeMm)).append('"');
            if((b.style&3)==1)sb.append(" Weight=\"700\"");
            // 7.1 所有颜色 CMYK ⇄ ARGB 双标:任一存储形式都互转补齐另一端
            float[] cmyk=OfficeDual.fmtCmykAny(b);
            if(cmyk!=null)sb.append(" UotxCMYK=\"").append(Math.round(cmyk[0]*100)).append('-')
                .append(Math.round(cmyk[1]*100)).append('-').append(Math.round(cmyk[2]*100))
                .append('-').append(Math.round(cmyk[3]*100)).append('"');
            int fc=OfficeDual.fmtColor(b,0);
            if(fc!=0){ sb.append(" FillColor=\"").append((fc>>16)&255).append(' ')
                .append((fc>>8)&255).append(' ').append(fc&255).append('"');
                sb.append(" UotxARGB=\"").append(ColorLogic.formatArgb(fc)).append('"'); }
            if(OfficeDual.fmtVal(b,"f").length()>0)
                sb.append(" UotxFont=\"").append(esc(OfficeDual.fmtVal(b,"f"))).append('"');
            if(OfficeDual.isSuper(b))sb.append(" UotxSuperscript=\"true\"");
            if(isTableCell(b)){ // 7.7 表格组/行列/网格样式登记
                sb.append(" UotxTable=\"").append(esc(OfficeDual.refBase(b))).append('"');
                String gv=OfficeDual.fmtVal(b,"g");
                sb.append(" UotxTableGrid=\"")
                  .append(esc(gv.length()>0?gv:TableLogic.defaultStyle().format()))
                  .append('"'); }
            if(isBookmark(b)) // 7.7 书签丝带登记(名称最多三字,旧长名原样登记)
                sb.append(" UotxBookmark=\"")
                  .append(esc(BookmarkLogic.nameOf(OfficeDual.refBase(b)))).append('"');
            if(OfficeDual.fmtVal(b,"d").length()>0)
                sb.append(" UotxDesign=\"").append(esc(OfficeDual.fmtVal(b,"d"))).append('"');
            if((b.style&16)!=0)sb.append(" Visible=\"false\"");
            sb.append(">\n");
            String[] lines=b.text.split("\n",-1);
            for(int i=0;i<lines.length;i++)
                sb.append("<ofd:TextCode X=\"0\" Y=\"")
                  .append(String.format(Locale.US,"%.2f",sizeMm*(i*1.35+0.88)))
                  .append("\">").append(esc(lines[i])).append("</ofd:TextCode>\n");
            sb.append("</ofd:TextObject>\n"); }
        sb.append(gridRibbonXml(pg,oid)); // 7.7 网格线/丝带 PathObject 矢量登记
        sb.append("</ofd:Layer></ofd:Content>\n");
        return sb.toString(); }
    /** UOTX/X包内XML参考层:单文件含全部页(OFD式TextObject),与IR同源可互验/兜底解析。 */
    static String documentXml(OfficeDual.Doc doc){
        Map<String,Integer> ids=mediaIds(doc);
        OfficeDual.Page p0=doc.pages.isEmpty()?new OfficeDual.Page():doc.pages.get(0);
        StringBuilder sb=new StringBuilder();
        sb.append("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n")
          .append("<!-- UOTX/X格式1.5 XML元素:XPS底+XML层,文字矢量零光栅,与document.fb同源 -->\n")
          .append("<ofd:Document xmlns:ofd=\"http://www.ofdspec.org/2016\" Format=\"UOTX/X\" FormatVersion=\"1.5\" Version=\"1.5\">\n<ofd:CommonData>\n")
          .append("<ofd:PageArea><ofd:PhysicalBox>0 0 ").append(mm(p0.w)).append(' ')
          .append(mm(p0.h)).append("</ofd:PhysicalBox></ofd:PageArea>\n")
          .append("<ofd:PublicRes>PublicRes.xml</ofd:PublicRes>\n</ofd:CommonData>\n<ofd:Pages>\n");
        for(int i=0;i<doc.pages.size();i++){ OfficeDual.Page pg=doc.pages.get(i);
            sb.append("<ofd:Page ID=\"").append(i+1).append("\" BaseLoc=\"Pages/Page_")
              .append(i).append("/Content.xml\">\n")
              .append(pageContentXml(doc,pg,ids,true)).append("</ofd:Page>\n"); }
        sb.append("</ofd:Pages>\n</ofd:Document>\n");
        return sb.toString(); }

    /** 导出.ofd:ZIP+XML(OFD.xml/Doc_0/Document.xml/Pages/PublicRes/Res原图)。 */
    static byte[] exportOfd(OfficeDual.Doc doc) throws Exception {
        Map<String,Integer> ids=mediaIds(doc);
        OfficeDual.Page p0=doc.pages.isEmpty()?new OfficeDual.Page():doc.pages.get(0);
        ByteArrayOutputStream bos=new ByteArrayOutputStream();
        ZipOutputStream z=new ZipOutputStream(bos); z.setLevel(9);
        put(z,"OFD.xml","<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n"
            +"<ofd:OFD xmlns:ofd=\"http://www.ofdspec.org/2016\" Version=\"1.1\" DocType=\"OFD\">\n"
            +"<ofd:DocBody><ofd:DocInfo><ofd:Title>"+esc(doc.title)+"</ofd:Title>"
            +"<ofd:Creator>UOTP Office</ofd:Creator></ofd:DocInfo>"
            +"<ofd:DocRoot>Doc_0/Document.xml</ofd:DocRoot></ofd:DocBody>\n</ofd:OFD>\n");
        StringBuilder docXml=new StringBuilder();
        docXml.append("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n")
          .append("<ofd:Document xmlns:ofd=\"http://www.ofdspec.org/2016\">\n<ofd:CommonData>\n")
          .append("<ofd:PageArea><ofd:PhysicalBox>0 0 ").append(mm(p0.w)).append(' ')
          .append(mm(p0.h)).append("</ofd:PhysicalBox></ofd:PageArea>\n")
          .append("<ofd:PublicRes>PublicRes.xml</ofd:PublicRes>\n</ofd:CommonData>\n<ofd:Pages>\n");
        for(int i=0;i<doc.pages.size();i++)
            docXml.append("<ofd:Page ID=\"").append(i+1)
              .append("\" BaseLoc=\"Pages/Page_").append(i).append("/Content.xml\"/>\n");
        docXml.append("</ofd:Pages>\n</ofd:Document>\n");
        put(z,"Doc_0/Document.xml",docXml.toString());
        put(z,"Doc_0/PublicRes.xml",publicResXml(doc,"Res"));
        for(int i=0;i<doc.pages.size();i++)
            put(z,"Doc_0/Pages/Page_"+i+"/Content.xml",
                "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n"
                +"<ofd:Page xmlns:ofd=\"http://www.ofdspec.org/2016\">\n"
                +pageContentXml(doc,doc.pages.get(i),ids,true)+"</ofd:Page>\n");
        Set<String> written=new HashSet<String>();
        for(String ref:ids.keySet()){ byte[] data=mediaBytes(doc,ref); if(data==null)continue;
            String fn=ref.substring(ref.lastIndexOf('/')+1);
            if(written.add(fn)){ z.putNextEntry(new ZipEntry("Doc_0/Res/"+fn));
                z.write(data); z.closeEntry(); } }
        for(Map.Entry<String,byte[]> e:doc.fontParts.entrySet()){
            String fn=e.getKey().substring(e.getKey().lastIndexOf('/')+1);
            if(written.add("font:"+fn)){ z.putNextEntry(new ZipEntry("Doc_0/Res/"+fn));
                z.write(e.getValue()); z.closeEntry(); } }
        z.close();
        int boxes=0; for(OfficeDual.Page pg:doc.pages)boxes+=pg.boxes.size();
        lastStats="OFD导出(ZIP+XML矢量):"+doc.pages.size()+"页/"+boxes+"盒/图片"+ids.size()+"原图";
        return bos.toByteArray(); }
    static void put(ZipOutputStream z,String name,String content) throws Exception {
        z.putNextEntry(new ZipEntry(name));
        z.write(content.getBytes(UotxTools.UTF8)); z.closeEntry(); }
    static byte[] mediaBytes(OfficeDual.Doc doc,String ref){
        return CoreLogic.mediaBytes(doc.media,ref); }
    static boolean isOfd(byte[] data,String name){
        if(name!=null&&name.toLowerCase(Locale.US).endsWith(".ofd"))return true;
        if(data==null||data.length<4||data[0]!='P'||data[1]!='K')return false;
        try{ ZipInputStream z=new ZipInputStream(new ByteArrayInputStream(data));
            ZipEntry e; int n=0;
            while((e=z.getNextEntry())!=null&&n++<40){
                if(e.getName().equals("OFD.xml"))return true; }
        }catch(Throwable ex){}
        return false; }

    /** 导入.ofd或UOTX内document.xml参考层 -> IR盒子(文字矢量)。 */
    static OfficeDual.Doc parseOfd(byte[] data,String name) throws Exception {
        Map<String,byte[]> entries=new LinkedHashMap<String,byte[]>();
        ZipInputStream z=new ZipInputStream(new ByteArrayInputStream(data));
        ZipEntry e; while((e=z.getNextEntry())!=null){
            ByteArrayOutputStream o=new ByteArrayOutputStream();
            byte[] buf=new byte[65536]; int r;
            while((r=z.read(buf))>0)o.write(buf,0,r);
            entries.put(e.getName(),o.toByteArray()); }
        z.close();
        String docKey=null;
        for(String k:entries.keySet())
            if(k.endsWith("Document.xml")||k.equals("uotx/document.xml")){ docKey=k; break; }
        if(docKey==null)throw new Exception("OFD包内无Document.xml");
        String docXml=new String(entries.get(docKey),UotxTools.UTF8);
        String base=docKey.contains("/")?docKey.substring(0,docKey.lastIndexOf('/')+1):"";
        OfficeDual.Doc doc=new OfficeDual.Doc();
        doc.title=name==null?"OFD 文档":name.replaceAll("(?i)\\.ofd$","");
        byte[] ofdXml=entries.get("OFD.xml");
        if(ofdXml!=null){ Matcher tm=Pattern.compile("<ofd:Title>([^<]*)</ofd:Title>")
                .matcher(new String(ofdXml,UotxTools.UTF8));
            if(tm.find()&&tm.group(1).trim().length()>0)doc.title=unesc(tm.group(1).trim()); }
        // PublicRes media id -> file
        Map<String,String> mediaById=new HashMap<String,String>();
        for(Map.Entry<String,byte[]> en:entries.entrySet())
            if(en.getKey().endsWith("PublicRes.xml")){
                Matcher m=Pattern.compile(
                    "<ofd:MultiMedia[^>]*ID=\"(\\d+)\"[^>]*>\\s*<ofd:MediaFile>([^<]*)</ofd:MediaFile>")
                    .matcher(new String(en.getValue(),UotxTools.UTF8));
                while(m.find())mediaById.put(m.group(1),m.group(2).trim()); }
        int[] pageSize=physicalBox(docXml);
        List<String> pageXmls=new ArrayList<String>();
        Matcher pm=Pattern.compile("<ofd:Page\\s[^>]*BaseLoc=\"([^\"]+)\"[^>]*(/>|>)")
            .matcher(docXml);
        List<String> baseLocs=new ArrayList<String>();
        while(pm.find())baseLocs.add(pm.group(1));
        boolean inline=docXml.contains("<ofd:TextObject")||docXml.contains("<ofd:ImageObject");
        if(inline&&baseLocs.size()>0){
            // UOTX参考层:页内容内联,按<ofd:Page切分
            String[] chunks=docXml.split("<ofd:Page\\s");
            for(int i=1;i<chunks.length;i++)pageXmls.add(chunks[i]);
        } else {
            for(String loc:baseLocs){ byte[] px=entries.get(base+loc);
                if(px==null)px=entries.get(loc);
                if(px!=null)pageXmls.add(new String(px,UotxTools.UTF8)); } }
        if(pageXmls.isEmpty())throw new Exception("OFD无页面内容");
        int pathIgnored=0,boxes=0;
        for(String px:pageXmls){
            OfficeDual.Page pg=new OfficeDual.Page();
            int[] ps=physicalBox(px);
            if(ps!=null){ pg.w=ps[0]; pg.h=ps[1]; }
            else if(pageSize!=null){ pg.w=pageSize[0]; pg.h=pageSize[1]; }
            pathIgnored+=count(px,"<ofd:PathObject");
            parseObjects(px,pg,mediaById,entries,doc);
            boxes+=pg.boxes.size(); doc.pages.add(pg); }
        doc.layoutLocked=true; doc.flowReflow=false;
        lastStats="OFD导入(ZIP+XML矢量):"+doc.pages.size()+"页/"+boxes+"盒"
            +(pathIgnored>0?"/PathObject未映射"+pathIgnored+"个(申报)":"");
        return doc; }
    static int count(String s,String sub){ int n=0,i=0;
        while((i=s.indexOf(sub,i))>=0){ n++; i+=sub.length(); } return n; }
    static int[] physicalBox(String xml){
        Matcher m=Pattern.compile("<ofd:PhysicalBox>([\\d.\\s-]+)</ofd:PhysicalBox>").matcher(xml);
        if(!m.find())return null;
        String[] p=m.group(1).trim().split("\\s+");
        if(p.length<4)return null;
        try{ return new int[]{(int)Math.round(Double.parseDouble(p[2])*100),
            (int)Math.round(Double.parseDouble(p[3])*100)}; }
        catch(Throwable e){ return null; } }
    static Map<String,String> attrs(String tag){
        Map<String,String> m=new HashMap<String,String>();
        Matcher am=Pattern.compile("([A-Za-z]+)=\"([^\"]*)\"").matcher(tag);
        while(am.find())m.put(am.group(1),am.group(2));
        return m; }
    static int[] boundaryUnits(String b){
        if(b==null)return new int[]{0,0,10000,1000};
        String[] p=b.trim().split("\\s+"); int[] out=new int[4];
        for(int i=0;i<4&&i<p.length;i++)
            try{ out[i]=(int)Math.round(Double.parseDouble(p[i])*100); }catch(Throwable e){}
        if(out[2]<=0)out[2]=10000; if(out[3]<=0)out[3]=1000;
        return out; }
    static void parseObjects(String xml,OfficeDual.Page pg,Map<String,String> mediaById,
            Map<String,byte[]> entries,OfficeDual.Doc doc){
        Matcher tm=Pattern.compile(
            "<ofd:TextObject\\s([^>]*)>(.*?)</ofd:TextObject>",Pattern.DOTALL).matcher(xml);
        while(tm.find()){ Map<String,String> a=attrs(tm.group(1));
            int[] bd=boundaryUnits(a.get("Boundary"));
            StringBuilder text=new StringBuilder();
            Matcher cm=Pattern.compile("<ofd:TextCode[^>]*>(.*?)</ofd:TextCode>",
                Pattern.DOTALL).matcher(tm.group(2));
            while(cm.find()){ if(text.length()>0)text.append('\n');
                text.append(unesc(cm.group(1))); }
            if(text.length()==0&&a.get("UotxTable")==null)continue;
            double sizeMm=4.23;
            try{ if(a.get("Size")!=null)sizeMm=Double.parseDouble(a.get("Size")); }
            catch(Throwable e){}
            int font=(int)Math.round(sizeMm*72.0/25.4*10);
            OfficeDual.Box b=new OfficeDual.Box(bd[0],bd[1],bd[2],bd[3],
                text.toString(),CoreLogic.clampI(font,60,720));
            b.kind=0;
            try{ if(a.get("Weight")!=null&&Integer.parseInt(a.get("Weight"))>=700)b.style|=1; }
            catch(Throwable e){}
            if("false".equals(a.get("Visible")))b.style|=16;
            if(a.get("UotxTable")!=null){ // 7.7 恢复表格组+网格样式
                b.ref=a.get("UotxTable");
                if(a.get("UotxTableGrid")!=null)
                    OfficeDual.setFmt(b,"g",a.get("UotxTableGrid")); }
            if(a.get("UotxBookmark")!=null){ // 7.7 恢复书签丝带+颜色
                b.ref="bookmark:"+a.get("UotxBookmark");
                if(a.get("UotxCMYK")!=null)
                    OfficeDual.setFmt(b,"c","cmyk-"+a.get("UotxCMYK")); }
            pg.boxes.add(b); }
        Matcher im=Pattern.compile("<ofd:ImageObject\\s([^>]*)/>").matcher(xml);
        while(im.find()){ Map<String,String> a=attrs(im.group(1));
            int[] bd=boundaryUnits(a.get("Boundary"));
            String file=mediaById.get(a.get("ResourceID"));
            String ref="";
            if(file!=null){ String fn=file.substring(file.lastIndexOf('/')+1);
                ref="media/"+fn;
                for(Map.Entry<String,byte[]> en:entries.entrySet())
                    if(en.getKey().endsWith("/"+fn)||en.getKey().equals(fn)){
                        doc.media.put(ref,en.getValue()); doc.media.put(fn,en.getValue()); break; } }
            OfficeDual.Box b=new OfficeDual.Box(bd[0],bd[1],bd[2],bd[3],"",120);
            b.kind=1; b.ref=ref;
            if("false".equals(a.get("Visible")))b.style|=16;
            pg.boxes.add(b); }
        Collections.sort(pg.boxes,new Comparator<OfficeDual.Box>(){
            public int compare(OfficeDual.Box a,OfficeDual.Box b){
                return a.y!=b.y?a.y-b.y:a.x-b.x; }}); }
}
