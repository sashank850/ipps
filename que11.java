package week1.workshop;


public class que11 {

    String title;
    String author;
    int year;

    public que11(String title, String author, int year) {
        this.title = title;
        this.author = author;
        this.year = year;
    }

    @Override
    public String toString() {
        return "Title: " + title +
               ", Author: " + author +
               ", Year: " + year;
    }

    public static void main(String[] args) {

        que11 b1 = new que11("Java Programming", "James", 2024);

        System.out.println(b1);
    }
}
