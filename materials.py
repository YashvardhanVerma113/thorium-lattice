import openmc

#fuel setup

fuel = openmc.Material(name="UO2 fuel")
fuel.add_element("U", 1.0, enrichment=3.1)
fuel.add_element("O",2.0)
fuel.set_density("g/cm3", 10.257)

#gap set up: thin layer of helium between fuel and cladding
gap = openmc.Material(name="Helium gap")
gap.add_element("He", 1.0)
gap.set_density("g/cm3", 0.0001786)

#cladding: metal tube that holds the fuel
clad = openmc.Material(name="Zircaloy-4")
clad.add_element("Zr", 0.9823, "wo")
clad.add_element("Sn", 0.0145, "wo")
clad.add_element("Fe", 0.0021, "wo")
clad.add_element("Cr", 0.0010, "wo")
clad.set_density("g/cm3",6.56)

#water to slow neutrons
water  = openmc.model.borated_water(boron_ppm=1300, density=0.743)
water.name = "Borated water"

#every material sits at 565K
for material in [fuel, gap, clad, water]:
    material.temperature = 565

if __name__ == "__main__":
    for material in [fuel, gap, clad, water]:
         print(material)
