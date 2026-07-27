# globals
f = ""
verts = [] 
faces = []  

def contents():
    global verts
    global faces

    for line in f:
        line = line.strip()
        line = line.split()
        if line is None: 
            break
        if len(line) == 0:
            continue

        firstChar = line[0]
        vertex = []
        face = []
        for i in range(1, len(line)):
            if firstChar == "v":
                vertex.append(float(line[i]))
            if firstChar == "f":
                if "//" in line[i]:
                    split_string = line[i].split("//")
                elif "/" in line[i]:
                    split_string = line[i].split("/")
                else:
                    split_string = [line[i]]

                face.append(int(split_string[0]) - 1)

        if firstChar == "f":
            faces.append(face)
        if firstChar == "v":
            verts.append(tuple(vertex))

    return (verts, faces)

def feed(path):
    global f 
    f = open(path)