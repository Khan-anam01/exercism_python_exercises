"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*args):
    """Return a list of wagons.

    :param: arbitrary number of wagons.
    :return: list - list of wagons.
    """
    *list_of_wagons, = *args,

    return list_of_wagons

def fix_list_of_wagons(each_wagons_id, missing_wagons):
    """Fix the list of wagons.

    :param each_wagons_id: list - the list of wagons.
    :param missing_wagons: list - the list of missing wagons.
    :return: list - list of wagons.
    """
  
    first, second, *rest = each_wagons_id
    wagons = [*rest, first, second]

    before, loco, *after = [], None, []
    for wagon in wagons:
        if wagon == 1:
            loco = wagon
            after = wagons[len(before)+1:]
            break
        before.append(wagon)

    # Rebuild final list
    return [*before, loco, *missing_wagons, *after]



def add_missing_stops(route, **stops):
    """Add missing stops to route dict.

    :param route: dict - the dict of routing information.
    :param: arbitrary number of stops.
    :return: dict - updated route dictionary.
    """
    stop = list(stops.values())
    route["stops"] = stop
    

    return route


def extend_route_information(route, more_route_information):
    """Extend route information with more_route_information.

    :param route: dict - the route information.
    :param more_route_information: dict -  extra route information.
    :return: dict - extended route information.
    """
    final_route = {**route, **more_route_information}

    return final_route


def fix_wagon_depot(wagons_rows):
    """Fix the list of rows of wagons.

    :param wagons_rows: list[list[tuple]] - the list of rows of wagons.
    :return: list[list[tuple]] - list of rows of wagons.
    """
    *wagon, = zip(*wagons_rows)
    return [list(row) for row in zip(*wagons_rows)]


print(fix_wagon_depot([
                    [(2, "red"), (4, "red"), (8, "red")],
                    [(5, "blue"), (9, "blue"), (13,"blue")],
                    [(3, "orange"), (7, "orange"), (11, "orange")],
                    ]))