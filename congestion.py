class CongestionAnalyzer:

    def calculate(

        self,

        people,

        vehicles,

        motion

    ):

        score = (

            people * 2 +

            vehicles * 1.5 +

            motion * 5

        )

        if score < 20:

            status = "LOW"

        elif score < 50:

            status = "MEDIUM"

        else:

            status = "HIGH"

        return score, status