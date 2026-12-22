# Java OOP — Turn-Based Battle Simulation Specification

## Overview and learning objectives
Console-based Java learning project demonstrating classes, objects, encapsulation, constructors, methods, loops and conditional logic through a hero-versus-boss battle.

## Functional requirements
- FR-01: Create Fighter objects with name, health, attack and defence.
- FR-02: Display current health for both fighters.
- FR-03: Let the player advance the battle turn-by-turn.
- FR-04: Calculate damage after defence, with a minimum damage value.
- FR-05: End when a fighter reaches zero health or player quits.
- FR-06: Display the winner after defeat.

## Non-functional requirements
Standard Java libraries only; readable naming; compile from a JDK command line; health cannot become negative.

## Proposed implementation
`Fighter` stores fighter attributes and attack/damage methods. `BattleSimulation` manages console interaction and the turn loop.

## Acceptance criteria and test plan
Compile with `javac BattleSimulation.java`; run the program; advance turns; verify health values; verify defeat and quit conditions.

## Scope and limitations
Small educational console simulation. No GUI, inventory, save system, multiplayer or advanced combat mechanics. This is a clean portfolio reference implementation and may differ from the historical classroom source. Understand the code before discussing it in interviews.
