local Parser = require("parser")
file = Parser:parse("hello.manhattan")

local function split(str, delimiter)
    local return_table = {}
    for k, v in string.gmatch(str, "([^" .. delimiter .. "]+)") 
    do
        return_table[#return_table+1] = k
    end
    return return_table
end

for i, v in ipairs(file) do
    file[i] = split(v, " ")
end

for _, v in ipairs(file) do
    local line = v
    for _, x in ipairs(line) do
        print(x)
    end
    print("---")
end