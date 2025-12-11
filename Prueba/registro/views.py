from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import RegistroCalificacion, Estudiante

# --- VISTA DE LISTADO (CORREGIDA) ---
def listar_calificaciones(request):
    # Traemos todos los registros de la base de datos
    calificaciones = RegistroCalificacion.objects.all()
    
    # Preparamos el HTML
    html = """
    <style>
        body { font-family: sans-serif; padding: 20px; }
        table { border-collapse: collapse; width: 100%; border: 1px solid #ddd; margin-top: 20px;}
        th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
        th { background-color: #f2f2f2; }
        .btn { display: inline-block; padding: 10px 20px; background: #007bff; color: white; text-decoration: none; border-radius: 5px; }
        h1 { color: #333; }
    </style>
    
    <h1>📋 Listado de Calificaciones</h1>
    
    <a href='/calificaciones/registrar/' class='btn'>+ Registrar Nueva Calificación</a>
    
    <table>
        <tr>
            <th>Estudiante</th>
            <th>Asignatura</th>
            <th>Nota</th>
            <th>Fecha</th>
        </tr>
    """
    
    # Si no hay calificaciones, mostramos un aviso
    if not calificaciones:
        html += "<tr><td colspan='4' style='text-align:center'>No hay registros guardados.</td></tr>"
    
    # Aquí estaba tu error: antes usabas 'usuario_registro', ahora usamos 'alumno'
    for cal in calificaciones:
        html += f"""
        <tr>
            <td>{cal.alumno.nombre_completo} <small>({cal.alumno.documento_id})</small></td>
            <td>{cal.asignatura}</td>
            <td>{cal.nota_obtenida}</td>
            <td>{cal.fecha_evaluacion}</td>
        </tr>
        """
        
    html += "</table>"
    return HttpResponse(html)

# --- VISTA DE REGISTRO (SIN CAMBIOS, PERO INCLUIDA PARA QUE NO FALLE) ---
def registrar_calificacion(request):
    estudiantes = Estudiante.objects.all()

    if request.method == 'POST':
        if 'btn_crear_estudiante' in request.POST:
            nombre = request.POST.get('nuevo_nombre')
            doc = request.POST.get('nuevo_documento')
            if nombre and doc:
                Estudiante.objects.create(nombre_completo=nombre, documento_id=doc)
            return redirect('registrar') # Recarga la página

        elif 'btn_guardar_nota' in request.POST:
            estudiante_id = request.POST.get('estudiante_id')
            asignatura = request.POST.get('asignatura')
            nota = request.POST.get('nota')
            fecha = request.POST.get('fecha')
            
            if estudiante_id and asignatura and nota and fecha:
                alumno_obj = Estudiante.objects.get(id=estudiante_id)
                RegistroCalificacion.objects.create(
                    alumno=alumno_obj,
                    asignatura=asignatura,
                    nota_obtenida=nota,
                    fecha_evaluacion=fecha
                )
                return redirect('listar') # Redirige al listado

    opciones = ""
    for est in estudiantes:
        opciones += f'<option value="{est.id}">{est.nombre_completo}</option>'

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Registrar</title>
        <style>
            body {{ font-family: sans-serif; padding: 20px; max-width: 600px; margin: auto; }}
            .card {{ border: 1px solid #ccc; padding: 20px; border-radius: 8px; margin-bottom: 20px; }}
            input, select {{ width: 100%; padding: 8px; margin: 5px 0; }}
            button {{ padding: 10px; width: 100%; cursor: pointer; margin-top: 10px; }}
        </style>
    </head>
    <body>
        <h1>🎓 Gestión Académica</h1>
        <div class="card" style="background:#e3f2fd;">
            <h3>1. Crear Alumno Nuevo</h3>
            <form method="post">
                <input type="text" name="nuevo_nombre" placeholder="Nombre Completo" required>
                <input type="text" name="nuevo_documento" placeholder="Matrícula/Cédula" required>
                <button type="submit" name="btn_crear_estudiante">Registrar Alumno</button>
            </form>
        </div>
        <div class="card">
            <h3>2. Asignar Nota</h3>
            <form method="post">
                <label>Alumno:</label>
                <select name="estudiante_id" required><option value="">-- Seleccione --</option>{opciones}</select>
                <label>Asignatura:</label> <input type="text" name="asignatura" required>
                <label>Nota:</label> <input type="number" step="0.01" name="nota" required>
                <label>Fecha:</label> <input type="date" name="fecha" required>
                <button type="submit" name="btn_guardar_nota" style="background:#28a745; color:white;">Guardar</button>
            </form>
        </div>
        <center><a href="/calificaciones/">Volver al Listado</a></center>
    </body>
    </html>
    """
    return HttpResponse(html)