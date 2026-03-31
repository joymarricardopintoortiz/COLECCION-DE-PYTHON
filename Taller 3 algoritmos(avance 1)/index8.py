alumnos = int(input("Ingrese el numero de alumnos: "))

for i in range(1, alumnos + 1):
    nombre = input("Ingrese el nombre del alumno #" + str(i) + ": ")

    print("Notas de matemática del alumno " + nombre + ": ")
    math_exam = float(input("Ingrese la nota del exámen de matemáticas del alumno " + nombre + ": ")) * .9
    math_tasks = float(input("Ingrese la nota de tareas de matemáticas del alumno " + nombre + ": ")) * .1
    math_grade = math_exam + math_tasks
    print("La nota final de matemáticas del alumno " + nombre + " es: " + str(math_grade))
    print("**********")

    print("Notas de fisica del alumno " + nombre + ": ")
    physics_exam = float(input("Ingrese la nota del exámen de fisica del alumno " + nombre + ": ")) * .8
    physics_tasks = float(input("Ingrese la nota de tareas de fisica del alumno " + nombre + ": ")) * .2
    physics_grade = physics_exam + physics_tasks
    print("La nota final de fisica del alumno " + nombre + " es: " + str(physics_grade))
    print("**********")

    print("Notas de quimica del alumno " + nombre + ": ")
    chemistry_exam = float(input("Ingrese la nota del exámen de quimica del alumno " + nombre + ": ")) * .85
    chemistry_tasks = float(input("Ingrese la nota de tareas de quimica del alumno " + nombre + ": ")) * .15
    chemistry_grade = chemistry_exam + chemistry_tasks
    print("La nota final de quimica del alumno " + nombre + " es: " + str(chemistry_grade))
    print("**********")

    promedio = (math_grade + physics_grade + chemistry_grade) / 3
    print("El promedio del alumno " + nombre + " es de:", promedio)
    print("____________________________________")