# Ejercicio 16: Cambiar la lista de invitados: Acaba de enterarse de que uno de sus invitados no podrá asistir, así que tiene que enviar un nuevo juego de invitaciones. Tendrá que pensar en otra persona para invitar.
# Empiece con el programa del ejercicio 15. Añada una llamada a print() al final del programa indicando el nombre del invitado que no puede asistir.
# Modifique la lista sustituyendo el nombre del invitado que no puede venir por el de otra persona a la que va a invitar en su lugar.
# Imprima un segundo grupo de mensajes de invitación, uno para cada persona que haya en la lista ahora.

lista_invitados = ["Willyrex", "Michael Jackson", "Arthur Dayne", "Robb Stark"]
no_asiste = "Michael Jackson"
lista_invitados.remove(no_asiste)

print(f"Buenas {lista_invitados[0]}, ¿Te gustaría venir a cenar conmigo?")
print(f"Buenas {lista_invitados[1]}, ¿Te gustaría venir a cenar conmigo?")
print(f"Buenas {lista_invitados[2]}, ¿Te gustaría venir a cenar conmigo?")