/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.ejercicioacertarnumero;

import java.util.Random;
import java.util.Scanner;
/**
 *
 * @author HP
 */
public class EjercicioAcertarNumero {

    public static void main(String[] args) {
        Random random = new Random();
        int numeroAleatorio = random.nextInt(101); // Número aleatorio entre 0 y 100
        String opcion;
        int intentos = 0;
        Scanner sc = new Scanner(System.in);

        System.out.println("¡Bienvenido al juego de adivinar el número!");
        System.out.println("He pensado un número entre 0 y 100. ¿Puedes adivinarlo?");

        do {
            System.out.print("Introduce tu número: ");
            int numeroElegido = sc.nextInt();
            intentos++;

            if (numeroAleatorio == numeroElegido) {
                System.out.println("¡Felicidades! Acertaste en el intento número " + intentos);
                break; // Salir del bucle si el usuario acierta
            } else if (numeroAleatorio > numeroElegido) {
                System.out.println("El número secreto es mayor.");
            } else {
                System.out.println("El número secreto es menor.");
            }

            System.out.print("¿Quieres seguir intentándolo? (S/N): ");
            opcion = sc.next(); // Leer la opción del usuario

        } while (opcion.equalsIgnoreCase("S"));

        System.out.println("¡Gracias por jugar! El número secreto era: " + numeroAleatorio);
        sc.close(); // Cerrar el Scanner
    }
}
