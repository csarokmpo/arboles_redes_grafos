import java.util.Scanner;

public class Demostracion{
    public static void main (String[] args){
        int continuar = 1;
        while(continuar == 1){
            demostracion();
            System.out.println("\n¿Desea realizar otra demostración? (1 para sí, 0 para no)");
            Scanner sc=new Scanner(System.in);
            continuar = sc.nextInt();
            if (continuar != 1) {
                System.out.println("¡Gracias por usar el programa de demostraciones!");
            }
        } 
    }

    public static void demostracion(){
        Scanner sc=new Scanner(System.in);
        
        System.out.println("Validacion de demostraciones\n");
        
        System.out.print("Introduce el valor de m: ");
        int m=sc.nextInt();

        System.out.print("Introduce el valor de n: ");
        int n=sc.nextInt();

        int k1=0,k2=0,k3=0;
        boolean m_par = false;
        boolean n_par = false;

        if (m%2==0){
            m_par = true;
            k1=m/2;
            System.out.println("\nEl valor de m es par (forma 2k), con k=" + k1);
        } else {
            k1=(m-1)/2;
            System.out.println("El valor de m es impar (forma 2k+1), con k=" + k1+"\n");
        }

        if (n%2==0){
            n_par = true;
            k2=n/2;
            System.out.println("El valor de n es par (forma 2k), con k=" + k2);
        } else {
            k2=(n-1)/2;
            System.out.println("El valor de n es impar (forma 2k+1), con k=" + k2+"\n");
        }
        

        if (m_par && n_par) {
            System.out.println("Demostración: Para todos los enteros, si m y n son pares, m+n es par\n");
            System.out.println("m = 2(" + k1 + "), n = 2(" + k2 + ")");
            System.out.println("m + n = 2(" + k1 + " + " + k2 + ")\n");
            int p=m + n;
            k3 = ((p)/2);
            System.out.println("m y n son pares, y su suma es " + p +", con forma 2k, con k=" + k3);
        } 
        
        else if (m_par && !n_par) {
            System.out.println("Demostración: Para todos los enteros, si m es par y n es impar, m+n es impar");
            int p=m + n;
            k3 = ((p-1)/2);
            System.out.println("m es par y n es impar, y su suma es " + p +", con forma 2k+1, con k=" + k3);
        } 
        
        else if (!m_par && n_par) {
            System.out.println("Demostración: Para todos los enteros, si m es impar y n es par, m+n es impar");
            int p=m + n;
            k3 = ((p-1)/2);
            System.out.println("m es impar y n es par, y su suma es " + p +", con forma 2k+1, con k=" + k3);
        } 
        
        else if (!m_par && !n_par) {
            System.out.println("Demostración: Para todos los enteros, si m y n son impares, m+n es par");
            int p =m+n;
            k3 = ((p)/2);
            System.out.println("m y n son impares, y su suma es "+p+", con forma 2k, con k=" + k3);
        }
    }
}