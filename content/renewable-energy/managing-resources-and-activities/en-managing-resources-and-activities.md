---
title: Managing Resources and Activities
draft: true
authors: 
---

## Introduction

This is a vision and a program for an industrial controller that manages resources and activities.

## Audience

This is for the people responsible for production and for sites. A site can be a farm, a compound, a living area with shared resources, or any other place that shares and manages its own resources.

## One simulator, growing

It began as a simulator of energy systems: solar, batteries, the grid connection, the loads of a site. Then it kept asking the next question, and each answer made it a little larger.

1. **Energy.** What does the site produce, store, draw and give back, minute by minute?
2. **Equipment.** Given the energy available, which machines can run now, and which can wait? Switching them on and off.
3. **Scheduling.** Not only on or off, but when: putting the heavy jobs where the power is cheap, green or plentiful, before anyone has to curtail.
4. **Suppliers.** A plan that knows its energy also knows when it can take a delivery, and when it cannot.
5. **Water.** A tank and its level, a pipe and its consumption, the flow of a river or the level of an artificial lake, the rain of the last 30 days, the water used.
6. **Survival.** All of it together: energy, machines, schedules, suppliers and water, the resources a place needs to keep going.

Every step kept the one before it. That is the point: these are not six systems, but one picture of resources and activities.

## An example: avocados

Take a facility that cleans, packs and stores avocados. Its freezers and cold rooms run on electricity, much of it from its own roof. When the cold rooms are full, or the sun is gone for three days and the batteries are low, the facility can tell its suppliers, "don't deliver now". When there is room and power, it can tell them, "deliver now". The same messages that steer a battery can steer a truck.

## The hub

Behind it sits a hub that does three things.

- **It reads.** Sensors for energy, water, temperature, levels and flows, wherever they are.
- **It recommends.** From what it reads, it helps the people who manage the place: what to run, when to order, what to hold back. It can use large language models to explain and to answer questions.
- **It tells people.** It messages the users where they are: by mail, by WhatsApp, by whatever they read.

The same hub serves very different places: industry, households, farming, water management and energy management.

## Who does what

No single company does all of this, and none needs to.

- **Energy: Oliva Energy.** Energy management behind the meter: what each asset does now and will do, and the steering of solar, batteries and loads within the limits of the grid connection.
- **Scheduling: Kjerner.** Planning and scheduling on its model-driven Alan Platform: capacity, production, people, materials and machines, with dependencies and business rules.
- **The machines and the whole: Ivor Jüchtern UG.** Industrial automation, the controllers that connect a plan to the machines, and the simulator that lets everyone see the whole before it is built.

Energy alone is a meter. Scheduling alone is a calendar. Together they become the management of resources and activities.

## Open questions

- Which first site: a factory, a farm, a packhouse?
- Which interface between the plan and the energy: a forecast in, a plan out, how often?
- Which sensors for water come first, and from where?

## Sources

- [Energy Flexibility in Production Planning](https://github.com/Ivor-Juechtern-UG/www/blob/main/content/renewable-energy/energy-flexibility-in-production-planning/en-energy-flexibility-in-production-planning.md) (draft)
- [Kjerner](https://www.kjerner.nl), [Alan Platform](https://www.kjerner.nl/alan-platform/), [Alan Planning](https://www.kjerner.nl/alan-planning/)
- [Phoenix Contact use case](https://www.plcnext-community.net/news/industrial-energy-management-ivor-juechtern/)
