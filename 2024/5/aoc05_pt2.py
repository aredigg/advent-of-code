with open('aoc05.text', 'r') as aoc_file:
    count_middle_pages = 0
    count_incorrect_middle_pages = 0
    # page ordering rules
    line = "1st"
    rules = set()
    while line != "":
        line = aoc_file.readline().strip()
        elements = line.split('|')
        if (len(elements) == 2):
            rules.add(tuple(line.split('|')))
    # page numbers of update
    line = "2nd"
    while line != "":
        line = aoc_file.readline().strip()
        pages = line.split(',')
        correct = True
        if (len(pages) > 1):
            for page in pages:
                before = True
                for check_page in pages:
                    if page == check_page:
                        before = False
                    elif before:
                        if (check_page, page) not in rules:
                            # print((page, check_page))
                            correct = False
                    else:
                        if (page, check_page) not in rules:
                            # print((check_page, page))
                            correct = False
            if correct:
                # print("Correct:", pages)
                count_middle_pages += int(pages[int(len(pages)/2)])
            else:
                # selection sort
                # print("Fixing: ", pages)
                for i in range(len(pages)):
                    for j in range(i, len(pages)):
                        if pages[i] != pages[j] and (pages[i], pages[j]) not in rules:
                            # print((pages[i], pages[j]))
                            pages[i], pages[j] = pages[j], pages[i]
                            # print(pages)
                count_incorrect_middle_pages += int(pages[int(len(pages)/2)])
    print(count_middle_pages)
    print(count_incorrect_middle_pages)
