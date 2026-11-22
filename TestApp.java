package testapp;

import java.util.Scanner;

public class TestApp {
    /**
     * @param args the command line arguments
     */
    public static void main(String[] args) {
        // TODO code application logic here
        Scanner in = new Scanner(System.in);
        System.out.print("1st num: ");
        double a = Double.valueOf(in.nextLine());
        System.out.print("2nd num: ");
        double b = Double.valueOf(in.nextLine());

        SimpleCalc sc = new SimpleCalc(a, b);
        System.out.println("a+b=" + sc.getSum());
        System.out.println("a-b=" + sc.getDiff());
        System.out.println("a*b=" + sc.getMult());
        System.out.println("a/b=" + sc.getDiv());
        System.out.println("GIT test application");
    }
}
