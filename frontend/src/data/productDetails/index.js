import { appliancesDetails } from "./appliances"
import { gamesDetails } from "./games"
import { headphonesDetails } from "./headphones"
import { healthDetails } from "./health"
import { homeDetails } from "./home"
import { laptopsDetails } from "./laptops"
import { smartfonyDetails } from "./smartfony"
import { tvDetails } from "./tv"

export const productDetails = {
  ...appliancesDetails,
  ...gamesDetails,
  ...headphonesDetails,
  ...healthDetails,
  ...homeDetails,
  ...laptopsDetails,
  ...smartfonyDetails,
  ...tvDetails,
}