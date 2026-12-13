function medir(a,v,r){
  const x=busquedaBinaria(a,v);
  // Tres defectos independientes sobre la salida.
  const variantes=[x===0?-1:x,x===a.length-1&&x>=0?-1:x,x===-1?0:x];
  return [x,variantes.map(y=>Number(y!==r))];
}
if(typeof module!=='undefined')module.exports=medir;
