import java.util.Scanner;

/**
 * Turn-Based Battle Simulation — Java OOP learning project.
 * Demonstrates classes, objects, encapsulation, methods and control flow.
 */
class Fighter {
    private final String name;
    private int health;
    private final int attack;
    private final int defense;

    Fighter(String name, int health, int attack, int defense) {
        this.name = name;
        this.health = health;
        this.attack = attack;
        this.defense = defense;
    }
    String getName() { return name; }
    int getHealth() { return health; }
    boolean isAlive() { return health > 0; }

    void takeDamage(int incoming) {
        int damage = Math.max(1, incoming - defense);
        health = Math.max(0, health - damage);
        System.out.println(name + " takes " + damage + " damage. HP: " + health);
    }
    void attack(Fighter target) {
        System.out.println(name + " attacks " + target.getName() + "!");
        target.takeDamage(attack);
    }
}

public class BattleSimulation {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        Fighter hero = new Fighter("Hero", 100, 22, 5);
        Fighter boss = new Fighter("Boss", 140, 17, 3);
        System.out.println("=== Turn-Based Battle Simulation ===");
        while (hero.isAlive() && boss.isAlive()) {
            System.out.println("\nHero HP: " + hero.getHealth()
                    + " | Boss HP: " + boss.getHealth());
            System.out.print("Press Enter to continue (q to quit): ");
            if (input.nextLine().trim().equalsIgnoreCase("q")) {
                System.out.println("Battle ended by player.");
                break;
            }
            hero.attack(boss);
            if (boss.isAlive()) boss.attack(hero);
        }
        if (!hero.isAlive()) System.out.println("\nThe boss wins.");
        else if (!boss.isAlive()) System.out.println("\nThe hero wins!");
        input.close();
    }
}
