import ComparaisonVie from '../components/ComparaisonVie.jsx'
import { EnTete } from '../components/ui.jsx'

/** Partie séparée : chaque tableau de bord reste centré sur sa compagnie, la comparaison n'apparaît qu'ici. */
export default function Comparaison() {
  return (
    <>
      <EnTete surtitre="Comparaison" titre="SanlamAllianz Vie et Belife Vie">
        Les deux tableaux de bord sont construits séparément. Cette page les met côte à côte sur les seuls éléments
        comparables : les risques vie notés avec le même code et les mêmes échelles, et les KRI de même formule et de mêmes
        seuils. Belife IARD, d'un autre métier, n'est pas comparée.
      </EnTete>
      <ComparaisonVie />
    </>
  )
}
