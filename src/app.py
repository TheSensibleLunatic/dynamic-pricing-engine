# src/app.py
from flask import Flask, request, jsonify
import numpy as np

app = Flask(__name__)

# In a real app, you would load your trained RL agent (e.g., a TensorFlow model)
# agent = tf.keras.models.load_model('models/dqn_pricing_agent')

@app.route('/get-price', methods=['POST'])
def get_price():
    data = request.get_json()
    if not data or 'state' not in data:
        return jsonify({'error': 'Invalid input'}), 400

    state = np.array(data['state']) # e.g., [time_of_day, inventory, competitor_price]
    
    # --- MOCK RESPONSE ---
    # This simulates the model's output for demonstration.
    # Action: 0=decrease, 1=hold, 2=increase
    action = np.random.choice([0, 1, 2]) 
    
    response = {
        'recommended_action': int(action)
    }
    # --- END MOCK RESPONSE ---

    # Real implementation would be:
    # state_tensor = tf.convert_to_tensor([state])
    # q_values = agent(state_tensor, training=False)
    # action = tf.argmax(q_values[0]).numpy()
    # response = {'recommended_action': int(action)}

    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True, port=5003)
