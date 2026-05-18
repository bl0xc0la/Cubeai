local HttpService = game:GetService("HttpService")

local CubeAIClient = {}
CubeAIClient.__index = CubeAIClient

function CubeAIClient.new(serverUrl)
	local self = setmetatable({}, CubeAIClient)
	self.ServerUrl = serverUrl or "http://127.0.0.1:8000"
	self.PlayerName = nil
	return self
end

function CubeAIClient:SetPlayer(name)
	self.PlayerName = name
end

function CubeAIClient:SendMessage(message)
	local url = self.ServerUrl .. "/chat"
	local body = HttpService:JSONEncode({
		message = message,
		player = self.PlayerName or tostring(math.random(1, 99999))
	})

	local success, response = pcall(function()
		return HttpService:PostAsync(url, body, Enum.HttpContentType.ApplicationJson, false)
	end)

	if not success then
		warn("[CubeAI] Request failed:", response)
		return nil
	end

	local data = HttpService:JSONDecode(response)
	return data.response
end

return CubeAIClient
