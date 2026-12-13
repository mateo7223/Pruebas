const j=new (require('jasmine'))();
j.loadConfig(require('./jasmine.json'));
j.exitOnCompletion=false;
j.env.clearReporters();
const filas=[];
j.env.addReporter({specDone:r=>filas.push({nombre:r.fullName,estado:r.status,ms:r.duration})});
j.execute().then(()=>console.log(JSON.stringify(filas)));
