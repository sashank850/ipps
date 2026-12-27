package week1.workshop;


public class que12 {

    double width;
    double height;

    public que12(double width, double height) {
        this.width = width;
        this.height = height;
    }

    @Override
    public String toString() {
        return "Rectangle Width: " + width +
               ", Height: " + height;
    }

    public static void main(String[] args) {

        que12 r1 = new que12(10.5, 5.5);

        System.out.println(r1);
    }
}
