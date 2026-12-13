import java.util.Scanner;

public class Demostracion{
    public static void main (String[] args){
        Scanner sc=new Scanner(System.in);
        
        System.out.println("Validacion de demostracion");
        System.out.println("Para todos los enteros, si m y n son pares, m+n es par");

        System.out.print("Introduce el valor de m: ");
        int m=sc.nextInt();

        System.out.print("Introduce el valor de n: ");
        int n=sc.nextInt();

        sc.close();

        int k1=0,k2=0,k3=0;
        boolean m_par = false;
        boolean n_par = false;

        if (m%2==0){
            m_par = true;
            k1=m/2;
            System.out.println("El valor de m es par");
            if (n%2==0){
                n_par = true;
                k2=n/2;
                System.out.println("El valor de n es par");
            } else {
                System.out.println("El valor de n es impar, no se puede representar en la forma 2k");
            }
        }else {
            System.out.println("El valor de m es impar, no se puede representar en la forma 2k");
        }

        if (m_par && n_par) {
            k3 = (k1 + k2);
            System.out.println("el resultado de la suma tiene la forma 2k, con k=" + k3);
        }
    }
}