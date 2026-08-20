from Solar_Plant_DGR import DGR

ac_capacity = 80.0
dc_capacity = 108.0
generation = 500.0
radiation = 5.98
inv_generation = {"Blk-1":200,
                  "Blk-2":220,
                  "Blk-3":100}
inv_dc_cap = {"Blk-1":100,
              "Blk-2":90,
              "Blk-3":110}

dg = DGR(ac_capacity,dc_capacity,generation,radiation,inv_generation,inv_dc_cap)

print("PR:",dg.calculate_pr())
print("AC CUF:",dg.calculate_ac_cuf())
print("DC CUF:",dg.calculate_dc_cuf())
print("SP_YIELD:",dg.calculate_sp_yield())
print("INV_SP_YIELD:",dg.calculate_inv_sp_yield())
print("INV_PR:",dg.calculate_inv_pr())
print("Expected_Generation:",dg.calculate_expected_generation(averaage_PR=78))
print("today_generation:",dg.find_generation_by_reading(last_reading=100,current_reading=200))
print("Plant Inside Generation Loss:",dg.calculate_plant_generation_loss())
print("Cumalative Radiation(Kwh/m2)):",dg.calculate_cumulative_radiation([1000,4000,2000,8000,10000]))
print("Generation Daviation:",dg.generation_daviation(average_PR=90))
print("Grid availability:",dg.calculate_grid_availability(total_generation_minutes=720,grid_breakdown_minutes=18))
print("Plant availability:",dg.calculate_plant_availability(total_generation_minutes=720,plant_breakdown_minutes=198))
print("DC AC Ratio:",dg.dc_ac_ratio(108,80))