import { useState } from "react";

export default function App() {
  const [prompt, setPrompt] = useState("");
  const [loading, setLoading] = useState(false);
  const [messages, setMessages] = useState([]);

  async function generateDesign() {
    if (!prompt.trim() || loading) return;

    const userMessage = {
      role: "user",
      content: prompt,
    };

    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/generate-design", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          prompt: prompt,
        }),
      });

      const data = await response.json();

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: data,
        },
      ]);
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: "❌ Unable to connect to backend.",
        },
      ]);
    }

    setLoading(false);
    setPrompt("");
  }

  return (
    <div className="min-h-screen bg-[#0f172a] text-white flex flex-col">
      {/* Header */}
      <div className="border-b border-gray-700 p-5 text-center">
        <h1 className="text-4xl font-bold">🏠 RoomWise AI</h1>
        <p className="text-gray-400 mt-2">
          Your AI Interior Design Agent
        </p>
      </div>

      {/* Chat */}
      <div className="flex-1 overflow-y-auto max-w-5xl mx-auto w-full p-8">

        {messages.length === 0 && (
          <div className="text-center mt-24">
            <h2 className="text-5xl font-bold">
              Design your dream room
            </h2>

            <p className="mt-5 text-gray-400 text-lg">
              👋 Hello! I'm RoomWise AI.
              <br />
              I can help you design beautiful rooms, recommend furniture, optimize layouts and stay within your budget.
            </p>

            <div className="mt-8 bg-[#1e293b] rounded-2xl p-6 max-w-3xl mx-auto">
              <h3 className="text-xl font-semibold">Try asking...</h3>

              <div className="mt-5 space-y-3 text-left">
                <div className="bg-slate-800 p-3 rounded-lg">
                  🏠 Design a Scandinavian living room under ₹2.5 lakh with lots of sunlight.
                </div>
                <div className="bg-slate-800 p-3 rounded-lg">
                  🛏 Design a modern bedroom with plenty of storage.
                </div>
                <div className="bg-slate-800 p-3 rounded-lg">
                  💼 Create a minimalist home office for work from home.
                </div>
              </div>
            </div>
          </div>
        )}

        {messages.map((msg, index) => (
          <div
            key={index}
            className={`mb-8 flex ${
              msg.role === "user" ? "justify-end" : "justify-start"
            }`}
          >
            {msg.role === "user" ? (
              <div className="bg-blue-600 rounded-2xl px-6 py-4 max-w-xl">
                {msg.content}
              </div>
            ) : typeof msg.content === "string" ? (
              <div className="bg-[#1e293b] rounded-2xl p-6 max-w-xl text-red-400">
                {msg.content}
              </div>
            ) : (
              <div className="bg-[#1e293b] rounded-2xl p-6 max-w-4xl w-full space-y-6">

                {/* Room Summary */}
                <div>
                  <h2 className="text-2xl font-bold">🏠 Design Summary</h2>
                  <p className="mt-3">{msg.content.room_details?.room_type}</p>
                  <p>Style: {msg.content.room_details?.style}</p>
                  <p>Dimensions: {msg.content.room_details?.dimensions}</p>
                  <p>Budget: ₹{msg.content.room_details?.budget?.toLocaleString()}</p>
                </div>

                {/* Products */}
                <div>
                  <h2 className="text-2xl font-bold">🛋 Recommended Furniture</h2>
                  <div className="grid gap-4 mt-4">
                    {msg.content.recommended_products?.map((item, i) => (
                      <div key={i} className="bg-slate-800 rounded-xl p-4">
                        <h3 className="font-bold text-lg">{item.name}</h3>
                        <p>Category: {item.category}</p>
                        <p className="text-xl mt-2">₹{item.price?.toLocaleString()}</p>
                        <p className="text-gray-300 mt-2 leading-relaxed">
                          {item.reason || "No item-specific rationale provided."}
                        </p>
                      </div>
                    ))}
                  </div>
                </div>

                {/* Budget */}
                <div>
                  <h2 className="text-2xl font-bold">💰 Budget</h2>
                  <p>Spent: ₹{msg.content.budget_summary?.spent?.toLocaleString()}</p>
                  <p>Remaining: ₹{msg.content.budget_summary?.remaining?.toLocaleString()}</p>
                  <div className="bg-gray-700 rounded-full h-3 mt-3">
                    <div
                      className="bg-green-500 h-3 rounded-full"
                      style={{
                        width: `${
                          (msg.content.budget_summary?.spent /
                            msg.content.budget_summary?.total_budget) *
                          100
                        }%`,
                      }}
                    ></div>
                  </div>
                </div>

                {/* Layout */}
                <div>
                  <h2 className="text-2xl font-bold">📐 Layout Analysis</h2>
                  <p>✅ {msg.content.layout_analysis?.status}</p>
                  <p>
                    Space Utilization: {msg.content.layout_analysis?.space_utilization}%
                  </p>
                </div>

                {/* AI Explanation */}
                <div>
                  <h2 className="text-2xl font-bold">🤖 AI Explanation</h2>
                  <p className="text-gray-300 leading-relaxed whitespace-pre-wrap">
                    {msg.content.explanation ||
                      msg.content.rationale ||
                      msg.content.ai_explanation ||
                      "No design explanation was generated for this plan."}
                  </p>
                </div>

              </div>
            )}
          </div>
        ))}

        {/* Dynamic Loading Thinking Box */}
        {loading && (
          <div className="bg-[#1e293b] rounded-2xl p-6 max-w-xl animate-pulse">
            <div className="flex items-center gap-3 text-xl font-semibold">
              {/* Spinning Loader */}
              <div className="w-5 h-5 border-2 border-purple-400 border-t-transparent rounded-full animate-spin"></div>
              <span>🤖 RoomWise AI is thinking...</span>
            </div>

            <div className="mt-5 space-y-2.5 text-gray-300 text-sm">
              <p className="text-green-400">✓ Understanding your room...</p>
              <p className="text-green-400">✓ Searching furniture catalog...</p>
              <p className="text-green-400">✓ Checking budget...</p>
              <p className="text-green-400">✓ Checking room layout...</p>
              <p className="text-purple-300 font-medium flex items-center gap-2">
                <span className="inline-block animate-bounce">✨</span>
                <span>Generating design narrative...</span>
              </p>
            </div>
          </div>
        )}

      </div>

      {/* Bottom Prompt */}
      <div className="border-t border-gray-700 p-5">
        <div className="max-w-5xl mx-auto flex gap-4">
          <textarea
            rows={3}
            disabled={loading}
            className="flex-1 rounded-xl bg-[#1e293b] border border-gray-600 p-4 text-white resize-none disabled:opacity-50"
            placeholder="Describe your dream room..."
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                generateDesign();
              }
            }}
          />

          <button
            onClick={generateDesign}
            disabled={loading}
            className="bg-white text-black px-8 rounded-xl font-bold hover:bg-gray-200 disabled:opacity-50 flex items-center justify-center gap-2"
          >
            {loading ? (
              <>
                <div className="w-4 h-4 border-2 border-black border-t-transparent rounded-full animate-spin"></div>
                <span>Thinking...</span>
              </>
            ) : (
              <span>✨ Generate</span>
            )}
          </button>
        </div>
      </div>
    </div>
  );
}