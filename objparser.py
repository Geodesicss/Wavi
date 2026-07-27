# globals
f = ""
verts = [] #[()]
faces = []  #[,0,1,2]

def ReadLine():
    line = f.readline()
    line = line.split(" ")
    return line

def contents():
    global verts
    global faces

    while True:
        line = ReadLine() # ["", "", ...]
        if line[0] == '':
            break
        
        firstChar = line[0]
        vertex = []
        for i in range(1, len(line)):
            if firstChar == "v":
                vertex.append(float(line[i]))
            if firstChar == "f":
                faces.append(int(line[i])-1)
        if firstChar == "v":
            verts.append(tuple(vertex))

    return (verts, faces)

def feed(path):
    global f 
    f = open(path)