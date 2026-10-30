

def readfile(filename:str):
    with open(filename, 'r') as f:
        project_count = int(f.readline())
        projects = {element[0]: int(element[1])
                    for line in f.readlines()
                    for element in [line.strip().split()]}
    return project_count, projects


def trade_votes(projects):
    final_votes = dict()

    def _helper(projects_left, depth = 0):
        print(projects_left)
        if len(projects_left) == 0:
            return
        
        trade_offer = None
        for id, votes in projects_left.items():
            if votes % 2 == 1:

                if trade_offer is None:
                    trade_offer = id
                else:
                    projects_left[id] -= 1
                    projects_left[trade_offer] += 1
                    trade_offer = None
        if trade_offer is not None:
            final_votes[trade_offer] = projects_left[trade_offer] << depth
            del projects_left[trade_offer]

        # optimal votes reached
        new_project_list = {}
        for id, votes in projects_left.items():
            if votes == 2:
                final_votes[id] = projects_left[id] << depth
            else:
                new_project_list[id] = votes >> 1


        _helper(new_project_list, depth+1)
        return

    _helper(projects)
    return final_votes


if __name__ == "__main__":
    filename = "testfiles/spenden06.txt"
    project_count, projects = readfile(filename)
    print(project_count, projects)

    print(trade_votes(projects))