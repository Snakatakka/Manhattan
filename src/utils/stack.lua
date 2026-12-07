Stack = {}
Instance = nil


function Stack:new()
    if Instance == nil then
        local o = {}
        setmetatable(o, self)
        self.__index = self
        Instance = o
    end

    return Instance
end

function Stack:pop()
    Stack:remove((#Stack - 1))
end

function Stack:push(value)
    Stack[#Stack-1] = value   
end

function Stack:clone()
    Stack:push(Stack[#Stack - 1])
end

function Stack:check()
    if Stack[#Stack - 1] == 0 then
        return false
    end

    return true
end

function Stack:equals()
    if Stack[#Stack-1] == Stack[#Stack-2] then
        Stack:push(1)
    else
        Stack:push(0)
    end
end

function Stack:calc(op)
    local x = Stack[#Stack - 1]
    local y = Stack[#Stack - 2]
    local z = nil
    Stack:pop()
    Stack:pop()
    
    if op == "+" then
        z = x + y
    elseif op == "-" then
        z = x - y
    elseif op == "*" then
        z = x * y
    elseif op == "," then
        z = x / y
    end

    Stack:push(z)
end

function Stack:out_as_int()
    print(Stack[#Stack - 1])
end

function Stack:out_as_ascii()
    print(string.char(Stack[#Stack - 1]))
end

return Stack