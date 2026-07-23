
class RadarReading:
    def __init__(self,plate_number, date, car_type, speed, seatbelt_status):
        self.plate_number = plate_number
        self.date = date
        self.car_type = car_type.strip().capitalize()
        self.speed = speed
        self.seatbelt_status = seatbelt_status.lower()


class Rules:
    def __init__(self,radar_reading):
        self.radar_reading = radar_reading

    speed_limits = {
        'Private car' : 80,
        'Truck' : 60,
        'Bus' : 70
    }

    def check_speed(self):
        allowed_speed = self.speed_limits.get(self.radar_reading.car_type,0)
        if self.radar_reading.speed > allowed_speed:
            return f'speed of {self.radar_reading.speed} exceeded max allowed {allowed_speed}'
        else:
            return None

    def check_seatbelt(self):
        if self.radar_reading.seatbelt_status != 'fastened':
            return f"seatbelt not fastened"
        return None

class Fine:
    def __init__(self,radar_reading,rule_violated):
        self.radar_reading = radar_reading
        self.rule_violated = rule_violated

    fees = {
        'Speed' : 150,
        'Seatbelt'  : 100
    }
    def violations(self):
        violations = []

        if self.rule_violated.check_speed() is not None:
            violations.append('Speed')

        if self.rule_violated.check_seatbelt() is not None:
            violations.append('Seatbelt')

        return violations


    def check_violations(self):
        print(f'Traffic Line for {self.radar_reading.car_type} {self.radar_reading.plate_number}')
        violations = self.violations()
        total = sum(self.fees[violation] for violation in violations)

        print(f'Total Amount : {total}')

        if not violations:
            print('No violations')
            return 

        print('Violations')

        if 'Seatbelt' in violations:
            print(f"{self.rule_violated.check_seatbelt()} : {self.fees['Seatbelt']}")

        if 'Speed' in violations:
            print(f"{self.rule_violated.check_speed()} : {self.fees['Speed']}")


class Analysis:
    def __init__(self,fines):
        self.fines = fines
    def number_of_violated_rules(self):
        speed_count = 0
        seatbelt_count = 0

        for fine in self.fines:
            violations = fine.violations()

            if "Speed" in violations:
                speed_count += 1

            if "Seatbelt" in violations:
                seatbelt_count += 1

        print(f"Total Number of Speed Violations : {speed_count}")
        print(f"Total Number of Seatbelt Violations : {seatbelt_count}")



class Main:
    @staticmethod
    def main():

        reading1 = RadarReading("A1234", "10 June", "Bus", 100, "fastened")
        reading2 = RadarReading("B5678", "10 June", "Truck", 90, "not fastened")
        reading3 = RadarReading("C9012", "10 June", "Private Car", 70, "fastened")
        reading4 = RadarReading("D3456", "10 June", "Private Car", 120, "not fastened")

        readings = [reading1, reading2, reading3, reading4]
        fines = []

        for reading in readings:
            rules = Rules(reading)
            fine = Fine(reading, rules)
            fines.append(fine)

            fine.check_violations()
            print("-" * 40)

        analysis = Analysis(fines)
        analysis.number_of_violated_rules()


if __name__ == "__main__":
    Main.main()