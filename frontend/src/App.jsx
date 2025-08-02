import { useState } from 'react';
import axios from './api';

function App() {
  const [story, setStory] = useState("You wake up in a mysterious forest. What do you do?");
  const [choice, setChoice] = useState("");

  const handleChoice = async (selected) => {
    const res = await axios.post('/next', {
      session_id: "test",
      previous_text: story,
      user_choice: selected
    });
    setStory(res.data.story);
  };

  return (
    <div className="p-6 max-w-xl mx-auto">
      <h1 className="text-2xl font-bold mb-4">AI Adventure</h1>
      <p className="mb-4 whitespace-pre-line">{story}</p>
      <div className="flex flex-col gap-2">
        {["Option 1", "Option 2", "Option 3"].map((opt, idx) => (
          <button
            key={idx}
            className="bg-blue-500 text-white px-4 py-2 rounded"
            onClick={() => handleChoice(opt)}
          >
            {opt}
          </button>
        ))}
      </div>
    </div>
  );
}

export default App;
