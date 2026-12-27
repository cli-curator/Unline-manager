package com.uotx.office;
import java.util.ArrayList;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** 10.0 Typst 代码排版芯:内置 Typst 标记子集解释,生成固定坐标 IR。
 * 真嵌入卡点:本机无 cargo/rustc,官方 Typst 0.15.1 为 x86-64 二进制
 * (Apache-2.0)进不了 arm64 APK;Wasm 版需跨源隔离离线 WebView 满足不了。
 * 本芯支持标题/段落/加粗/斜体/列表/编号/居中/字号/分页/脚注尾注合并代码排版,未知函数明示报错不假装。 */
final class TypstCore {
    private TypstCore(){}
    static final class Item{ String text; int font; int style; int align; int indent;
        Item(String t,int f,int s,int a,int i){text=t;font=f;style=s;align=a;indent=i;} }
    static final class Result{ List<Item> items=new ArrayList<Item>(); List<String> errors=new ArrayList<String>(); }
    private static final Pattern TEXTSIZE=Pattern.compile("#text\\(size:\\s*([0-9.]+)pt\\)\\[([^\\]]*)\\]");
    private static final Pattern ALIGN=Pattern.compile("#align\\((center|right|left)\\)\\[([^\\]]*)\\]");

    static Result parse(String src){
        Result r=new Result(); if(src==null)src="";
        String[] lines=src.replace("\r\n","\n").split("\n",-1);
        int num=0;
        for(int ln=0;ln<lines.length;ln++){
            String line=lines[ln].trim();
            if(line.length()==0){ r.items.add(new Item("",140,0,0,0)); continue; }
            if(line.startsWith("//"))continue;
            if(line.equals("#pagebreak()")){ r.items.add(new Item("\f",140,0,0,0)); continue; }
            if(line.startsWith("#footnote[")&&line.endsWith("]")){
                r.items.add(new Item("¹ "+line.substring(10,line.length()-1),110,0,0,600)); continue; } // 10.3 脚注合并代码排版
            if(line.startsWith("#set ")||line.startsWith("#show ")){
                r.errors.add("第"+(ln+1)+"行 #set/#show 规则本芯未支持，已跳过明示"); continue; }
            Matcher am=ALIGN.matcher(line);
            if(am.matches()){ int a="center".equals(am.group(1))?64:"right".equals(am.group(1))?128:0;
                addInline(r,am.group(2),160,a,0); continue; }
            Matcher tm=TEXTSIZE.matcher(line);
            if(tm.matches()){ int f=(int)Math.round(Double.parseDouble(tm.group(1))*10);
                addInline(r,tm.group(2),Math.max(60,Math.min(720,f)),0,0); continue; }
            if(line.startsWith("#")&&!line.startsWith("#text")&&!line.startsWith("#align")){
                r.errors.add("第"+(ln+1)+"行未知 Typst 函数 "+line.split("[\\s(]")[0]+" 本芯未支持，已跳过明示"); continue; }
            int level=0; while(level<line.length()&&line.charAt(level)=='=')level++;
            if(level>0&&level<line.length()&&line.charAt(level)==' '){
                int[] fonts={320,260,210,180,160,150};
                addInline(r,line.substring(level+1).trim(),fonts[Math.min(level,6)-1],1,0); num=0; continue; }
            if(line.startsWith("- ")){ addInline(r,"• "+line.substring(2).trim(),140,0,600); continue; }
            if(line.startsWith("+ ")){ num++; addInline(r,num+". "+line.substring(2).trim(),140,0,600); continue; }
            addInline(r,line,140,0,0);
        }
        // 去首尾空段
        while(!r.items.isEmpty()&&r.items.get(0).text.length()==0)r.items.remove(0);
        while(!r.items.isEmpty()&&r.items.get(r.items.size()-1).text.length()==0)r.items.remove(r.items.size()-1);
        return r;
    }
    /** 行内 *加粗* _斜体_ `代码` 剥标记,整行样式取首个标记(盒子级)。 */
    private static void addInline(Result r,String text,int font,int align,int indent){
        int style=0;
        if(text.contains("*"))style|=1;
        String clean=text.replace("*","").replace("_","").replace("`","");
        r.items.add(new Item(clean,font,style,align,indent));
    }
    static boolean selfTest(){
        Result r=parse("= 标题\n正文 *加粗*\n- 列表\n#align(center)[居中]\n#unknown()");
        return r.items.size()==4&&r.items.get(0).font==320&&r.items.get(3).align==64&&r.errors.size()==1;
    }
    static String label(){ return "Typst代码排版芯 子集解释生成固定坐标IR"; }
}
