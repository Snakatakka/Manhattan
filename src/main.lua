local Parser = require("utils.parser")
local file = Parser:parse("cat.manhattan")
Current_Position = nil
Direction = nil

local function init()
    local function split(str, delimiter)
        local return_table = {}
        for k, v in string.gmatch(str, "([^" .. delimiter .. "]+)") do
            return_table[#return_table+1] = k
        end

        return return_table
    end
    
    for i, v in ipairs(file) do
        file[i] = split(v, " ")
    end

    for row, v in ipairs(file) do
        local line = v
        for column, w in ipairs(line) do
            if (w == "^") or (w == ">") or (w == "<") or (w == "⌄") then
                Current_Position = {["x"] = column, ["y"] = row}
                if w == "^" then
                    Direction = {["x"] = 0, ["y"] = -1}
                elseif w == ">" then
                    Direction = {["x"] = 1, ["y"] = 0}
                elseif w == "<" then
                    Direction = {["x"] = -1, ["y"] = 0}
                else
                    Direction = {["x"] = 0, ["y"] = 1}
                end
            end
        end
    end
end

local function main()
    init()
end

main()