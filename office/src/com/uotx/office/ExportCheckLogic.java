package com.uotx.office;
/** 9.1 导出闭环: 导出前完整性预检:空文档/超限明示不假成功。纯逻辑中央一处,桌面可断言。 */
final class ExportCheckLogic{private ExportCheckLogic(){}
 static int clamp(int v,int lo,int hi){return v<lo?lo:(v>hi?hi:v);}
 static boolean overlap(int ax,int ay,int aw,int ah,int bx,int by,int bw,int bh){
  return ax<bx+bw&&bx<ax+aw&&ay<by+bh&&by<ay+ah;}
 static int score(int a,int b){return clamp(a+b,0,100);}
 static boolean selfTest(){
  if(clamp(5,0,3)!=3||clamp(-1,0,3)!=0)return false;
  if(!overlap(0,0,10,10,5,5,10,10))return false;
  if(overlap(0,0,10,10,10,0,10,10))return false;
  return score(40,50)==90&&score(90,90)==100;}
 static boolean exportable(int pages,long bytes){return pages>0&&bytes>0&&bytes<512L*1024*1024;}
 static String verdict(int pages,long bytes){return exportable(pages,bytes)?"可导出":"不可导出明示";}
 static String label(){return "导出前完整性预检";}}
