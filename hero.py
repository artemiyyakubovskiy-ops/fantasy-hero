hero_name = "Арагорн"
def run():
    print(f"{hero_name} стрімко біжить уперед")

    def fight():
        print(f"{hero_name} атакує ворога мечем")

        def say():
            print(f"{hero_name} вітає своїх союзників")

            def dance():
                print(f"{hero_name} виконує переможний танець")

                def defend():
                    print(f"{hero_name} піднімає щит для захисту")

                    def rest():
                        print(f"{hero_name} відпочиває біля багаття")
                        run()
                        fight()
                        say()
                        dance()
                        defend()
                        rest()
