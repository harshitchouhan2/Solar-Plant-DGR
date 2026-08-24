import matplotlib.pyplot as plt
class DGR:
    """ 
    Units used inside this class is mentioned below 
    DC Installed Capacity	:  kWp 
    Radiation/POA/GTI/GHI	:  kWH/M2 
    DC Power                :  kW 
    DC Voltage              :  V 
    DC Current              :  A 
    Frequency               :  Hz 
    Cabinet Temp.           :  C 
    Specific Yield          :  kWh/kWp 
    Energy till Date        :  MWh 
    Voltage                 :  V 
    Current                 :  A 
    Today’s Energy          :  kWh 
    Active Power            :  kW 
    AC Power Percent     	:  % 
    Reactive Power          :  kVAR 
    Temperature             :  C 
    Specific Power          :  kW/kWp 
    PR                      :  % 
    DC_CUF                  :  % 
    AC_CUF                  :  % 
 
    """ 
 
    def __init__( 
        self, 
        plant_ac_capacity: float | int = 0.0, 
        plant_dc_capacity: float | int = 0.0, 
        generation: float | int = 0.0, 
        poa_radiation: float | int = 0.0, 
        inv_generation: dict[str, int | float ] | None = None, 
        inv_dc_cap: dict[str, int | float ] | None = None 
    ) -> None: 
 
        # Store the total installed AC capacity of the plant.
        self.plant_ac_capacity = plant_ac_capacity 

        # Store the total installed DC capacity of the plant.
        self.plant_dc_capacity = plant_dc_capacity 

        # Store the total plant generation.
        self.generation = generation 

        # Store the Plane of Array (GTI) radiation value.
        self.poa_radiation = poa_radiation 

        # Store inverter-wise generation data
        self.inv_generation = inv_generation if inv_generation is not None else {} 

        # Store inverter-wise DC capacity data
        self.inv_dc_cap = inv_dc_cap if inv_dc_cap is not None else {} 
 
    def validate(self) -> bool: 
        # Validate AC capacity. 
        if not isinstance(self.plant_ac_capacity, (int, float)): 
            return False 
 
        # Validate DC capacity. 
        if not isinstance(self.plant_dc_capacity, (int, float)): 
            return False 
 
        # Validate plant generation. 
        if not isinstance(self.generation, (int, float)): 
            return False 
 
        # Validate POA radiation. 
        if not isinstance(self.poa_radiation, (int, float)): 
            return False 
 
        # Validate inverter generation dictionary. 
        if not isinstance(self.inv_generation, dict): 
            return False 
 
        # Validate inverter DC capacity dictionary. 
        if not isinstance(self.inv_dc_cap, dict): 
            return False 
 
        # AC capacity must be greater than zero to perform calculations.
        if self.plant_ac_capacity <= 0: 
            return False 
 
        # DC capacity must be greater than zero to perform calculations.
        if self.plant_dc_capacity <= 0: 
            return False 
 
        # POA radiation must be greater than zero to calculate PR.
        if self.poa_radiation <= 0: 
            return False 
 
        return True 
 
    def calculate_pr(self)-> float | str: 
        # Calculate Performance Ratio (PR) of the plant.
        # PR = Generation × 100 / (POA Radiation × DC Capacity)
        if self.validate(): 
            pr = self.generation*100/(self.poa_radiation*self.plant_dc_capacity) 
            pr = round(pr,2) 
            return pr
        return "unable to Calculate PR" 
     
    def calculate_ac_cuf(self)-> float | str: 
        # Calculate AC Capacity Utilization Factor (AC CUF).
        # AC CUF = Generation × 100 / (24 × AC Capacity)
        if self.validate(): 
            ac_cuf = self.generation*100/(24*self.plant_ac_capacity) 
            ac_cuf = round(ac_cuf,2) 
            return ac_cuf 
        return "unable to Calculate AC CUF" 
     
    def calculate_dc_cuf(self)-> float | str: 
        # Calculate DC Capacity Utilization Factor (DC CUF).
        # DC CUF = Generation × 100 / (24 × DC Capacity)
        if self.validate(): 
            dc_cuf = self.generation*100/(24*self.plant_dc_capacity) 
            dc_cuf = round(dc_cuf,2) 
            return dc_cuf 
        return "unable to Calculate DC CUF" 
     
    def calculate_sp_yield(self)-> float | str: 
        # Calculate plant Specific Yield.
        # Specific Yield = Generation / DC Capacity
        if self.validate(): 
            sp_yield = self.generation/self.plant_dc_capacity 
            sp_yield = round(sp_yield,2) 
            return sp_yield 
        return "unable to Calculate sp_yield" 
     
    def calculate_inv_sp_yield(self)-> dict[str,float]: 
        # Dictionary to store inverter-wise Specific Yield.
        sp_yield = {} 
        for inv in self.inv_generation: 
            # Calculate Specific Yield only when DC capacity is available for the inverter.
            if inv in self.inv_dc_cap: 
                sp_yield[inv] = round(self.inv_generation[inv]/self.inv_dc_cap[inv],3) 
        return sp_yield 
     
    def calculate_inv_pr(self)-> dict[str,float]: 
        # Dictionary to store inverter-wise Performance Ratio.
        inv_pr = {}
        for inv in self.inv_generation: 
            # Calculate inverter PR only when DC capacity is available for the inverter.
            if inv in self.inv_dc_cap: 
                inv_pr[inv] = round(self.inv_generation[inv]*100/(self.poa_radiation*self.inv_dc_cap[inv]),2) 
        return inv_pr 
     
    def calculate_expected_generation(self,averaage_PR:float)-> float: 
        # Expected Energy  = Plant Capacity (kWh) * Avg(PR) * POA (kWh/m²) 
        # Calculate expected generation using the target PR.
        expected_energy = (self.plant_dc_capacity * averaage_PR * self.poa_radiation)/100 

        expected_energy = round(expected_energy,2) 
        return expected_energy 
     
    def find_generation_by_reading(self,last_reading:float,current_reading:float)-> float: 
        # Calculate generation between the last and current meter reading.
        # Generation = Current Reading - Last Reading.
        return current_reading-last_reading 
     
    def calculate_plant_generation_loss(self)-> float | str: 
        # Validate plant values before calculating generation difference.
        if self.validate():
            inv_generation_sum = round(((self.inv_generation_sum()/1000)-self.generation),2)
            return (inv_generation_sum/self.generation)*100
        return "unable to Calculate Plant Inside Generation Loss" 
 
    def calculate_cumulative_radiation(self,total_instantenous_radiation:list[int])-> float: 
        # Calculate cumulative radiation from instantaneous radiation readings.
        # Division by 60000 is based on the assumed sampling interval/conversion factor.
        return round((sum(total_instantenous_radiation))/60000,2) 
 
    def generation_daviation(self,average_PR:float,)-> float: 
        # Calculate generation deviation between expected and actual generation.
        # Positive value means expected generation is higher than actual generation.
        return round(self.calculate_expected_generation(average_PR)-self.generation,2) 
 
    def calculate_grid_availability(self,total_generation_minutes:int,grid_breakdown_minutes:int)-> float: 
        # Calculate grid availability percentage.
        # Grid Availability = (1 - Grid Breakdown Minutes / Total Generation Minutes) × 100
        return round((1-(grid_breakdown_minutes/total_generation_minutes))*100,2) 
 
    def calculate_plant_availability(self,total_generation_minutes:int,plant_breakdown_minutes:int)-> float: 
        # Calculate plant availability percentage.
        # Plant Availability = (1 - Plant Breakdown Minutes / Total Generation Minutes) × 100
        return round((1-(plant_breakdown_minutes/total_generation_minutes))*100,2) 
     
    def dc_ac_ratio(self,dc_capacity,ac_capacity)-> float: 
        # Calculate the DC to AC capacity ratio.
        # DC/AC Ratio = DC Capacity / AC Capacity
        return round(dc_capacity/ac_capacity,2)
    
    def inv_generation_sum(self)-> float:
        # Calculate the total generation from all available inverters.
        return sum(self.inv_generation.values())

    def inv_sp_yield_compare(self)-> dict[str,float]:
        # Calculate inverter-wise Specific Yield.
        inv_sp_yield = self.calculate_inv_sp_yield()

        # Find the maximum Specific Yield among all available inverters.
        max_inv_sp_yield = max(inv_sp_yield.values())

        # Dictionary to store the percentage-wise Specific Yield comparison.
        percentage_wise_sp_yield_comparision = {}

        # Compare each inverter's Specific Yield against the highest inverter Specific Yield.
        for inv in inv_sp_yield:
            # Calculate the percentage difference from the highest Specific Yield.
            percentage_wise_sp_yield_comparision[inv] = round((inv_sp_yield[inv]-max_inv_sp_yield)*100/max_inv_sp_yield,2)

        return percentage_wise_sp_yield_comparision