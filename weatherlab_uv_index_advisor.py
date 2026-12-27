"""UV index estimator."""
import math
CLOUD={"clear":1.0,"scattered":0.85,"broken":0.6,"overcast":0.3,"rain":0.2}
SKIN_MINS_AT_UVI1={1:67,2:100,3:133,4:200,5:267,6:400}  # approx minutes to MED at UVI=1 scaled

def uv_index(solar_elevation_deg, ozone_du=300, altitude_m=0, cloud="clear", albedo=0.05):
    if solar_elevation_deg<=0: return 0.0
    # empirical: UVI ~ 12.5 * sin(elev)^1.3 adjusted
    base=12.5*(math.sin(math.radians(solar_elevation_deg))**1.3)
    ozone_factor=(300/ozone_du)**1.1
    altitude_factor=1+0.06*(altitude_m/1000)  # +6% per km approx (conservative)
    return round(base*ozone_factor*altitude_factor*CLOUD[cloud]*(1+albedo),1)

def category(uvi):
    if uvi<3: return "Low - no protection needed"
    if uvi<6: return "Moderate - seek shade midday"
    if uvi<8: return "High - sunscreen, hat, sunglasses"
    if uvi<11: return "Very high - avoid midday sun"
    return "Extreme - stay indoors midday"

def safe_minutes(uvi, skin_type=3):
    if uvi<=0: return None
    return round(SKIN_MINS_AT_UVI1[skin_type]/uvi)

if __name__=="__main__":
    for elev,cloud in [(70,"clear"),(45,"scattered"),(20,"clear"),(60,"overcast"),(85,"clear")]:
        uvi=uv_index(elev,cloud=cloud)
        print(f"Sun {elev}deg {cloud}: UVI {uvi} | {category(uvi)} | Safe ~{safe_minutes(uvi)} min (skin III)")
    print(f"Altitude effect 0m vs 3000m at 60deg: {uv_index(60)} vs {uv_index(60,altitude_m=3000)}")
