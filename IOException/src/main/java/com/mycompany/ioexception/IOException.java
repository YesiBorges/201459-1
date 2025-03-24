/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.ioexception;

/**
 *
 * @author HP
 */
public class IOException {

    public static void main(String[] args) {
        int numero1=6;
        int numero2=0;
        
                
        try {
            
double division = numero1/numero2;
System.out.println(division);
//resultado = 10 / 0; // Esto genera una
//excepción
} catch (Exception e) { //ArithmeticException e
    System.out.println(e.getMessage());
System.out.println("Error: No se puede dividir por cero.");
}
    }
}
