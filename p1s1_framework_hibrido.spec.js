// Parte 1 · Sección 1: mini-framework híbrido sobre Jasmine.
// Agrega a Jasmine: espías personalizados, pruebas de integración automáticas y datos generados según el tipo.
// Ejecutar: npx jasmine p1s1_framework_hibrido.spec.js

// ---------------- Sistema bajo prueba: una tienda pequeña (puedes usar el tuyo) ----------------
const subtotal = (items) => items.reduce((suma, i) => suma + i.precio * i.cantidad, 0); // suma precio × cantidad
const conIva = (valor) => valor * 1.15;                                // agrega el IVA del 15 %
const redondear = (valor) => Math.round(valor * 100) / 100;            // deja 2 decimales
function procesarPedido(items, notificar) {                            // calcula el total y avisa al cliente
  const total = redondear(conIva(subtotal(items)));                    // integra los tres módulos
  notificar(`Total a pagar: ${total}`);                                // dependencia externa (correo, SMS…)
  return total;                                                        // devuelve el total
}

// ---------------- 1. Espía personalizado ----------------
function espia(implementacion = () => undefined) {                     // crea un doble de prueba
  const registro=[]; // Historial privado de este doble
  function doble(...args){ // Acepta cualquier aridad
    const evento={args}; // Conserva los argumentos
    registro.push(evento); // Registra incluso llamadas fallidas
    try {return evento.resultado=implementacion.apply(this,args);} // Respeta el receptor
    catch(error){evento.error=error; throw error;} // Propaga la excepción
  }
  doble.veces=()=>registro.length; // Cuenta invocaciones
  doble.llamadaCon=(...a)=>registro.some(e=>require('node:util').isDeepStrictEqual(e.args,a)); // Compara estructuras
  doble.historial=()=>registro.slice(); // Copia la lista
  return doble; // Entrega el doble
}
const fc=require('fast-check');
function generar(tipo,cantidad=100){
  const entero=fc.integer({min:1,max:100});
  const decimal=entero.map(x=>x/10);
  const tipos={entero,decimal,item:fc.record({precio:decimal,cantidad:entero})};
  if(!Object.hasOwn(tipos,tipo)||!Number.isInteger(cantidad)||cantidad<0) throw Error('Datos inválidos');
  return fc.sample(tipos[tipo],{seed:34,numRuns:cantidad});
}
function integracionAutomatica(nombre,modulos,casos){
  describe(nombre,()=>casos.forEach(([entrada,esperado],i)=>{
    it('cadena '+i,()=>expect(modulos.reduce((x,f)=>f(x),entrada)).toBe(esperado));
  }));
}
integracionAutomatica('Pedido',[subtotal,conIva,redondear],[[[],0],[[{precio:10,cantidad:2}],23],[[{precio:1.23,cantidad:3}],4.24]]);
it('aviso único por pedido',()=>{
  const aviso=espia(x=>x.length);
  generar('item').forEach(item=>{
    const total=procesarPedido([item],aviso);
    expect(total).toBeGreaterThan(0);
    expect(aviso.llamadaCon('Total a pagar: '+total)).toBeTrue();
  });
  expect(aviso.veces()).toBe(100);
  expect(aviso.historial()[0].resultado).toBe(aviso.historial()[0].args[0].length);
});
it('tipos y errores',()=>{
  expect(generar('decimal').length).toBe(100);
  expect(generar('entero').every(Number.isInteger)).toBeTrue();
  expect(()=>generar('otro')).toThrow();
  expect(espia()()).toBeUndefined();
});

it('conserva y propaga errores de notificación',()=>{
  const error=new Error('envío fallido');
  const aviso=espia(()=>{throw error;});
  expect(()=>procesarPedido([],aviso)).toThrow(error);
  expect(aviso.historial()[0].error).toBe(error);
});
