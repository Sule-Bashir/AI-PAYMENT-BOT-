import re

print("🚀 AI PAYMENT AGENT - ARC BLOCKCHAIN READY")
print("==========================================")

def understand_payment(command):
    """AI that understands payment commands"""
    patterns = [
        (r'tip\s+@?(\w+)\s+(\d+)\s+usdc', 'tip'),
        (r'send\s+(\d+)\s+usdc\s+to\s+@?(\w+)', 'send'),
        (r'pay\s+@?(\w+)\s+(\d+)\s+usdc', 'pay')
    ]
    
    for pattern, action in patterns:
        match = re.search(pattern, command.lower())
        if match:
            if action == 'tip':
                return {
                    'action': 'tip',
                    'to': match.group(1),
                    'amount': match.group(2),
                    'message': f"✅ AI understood: Tip {match.group(2)} USDC to {match.group(1)}"
                }
            elif action == 'send':
                return {
                    'action': 'send', 
                    'amount': match.group(1),
                    'to': match.group(2),
                    'message': f"✅ AI understood: Send {match.group(1)} USDC to {match.group(2)}"
                }
    
    return {'action': 'unknown', 'message': '❌ Try: "tip @alice 5 USDC"'}

def simulate_blockchain(action_data):
    """Simulate blockchain transaction"""
    print(f"🔗 BLOCKCHAIN EXECUTION:")
    print(f"   Network: Arc")
    print(f"   Token: USDC")
    print(f"   Amount: {action_data['amount']}")
    print(f"   Recipient: {action_data['to']}")
    print(f"   Status: ✅ Success")
    print(f"   Gas: Gasless (Circle Paymaster)")

print("💬 Enter a payment command or 'quit' to exit")
print("Examples: 'tip @alice 5 USDC' or 'send 10 USDC to bob'")

while True:
    command = input("\n👉 Your command: ")
    
    if command.lower() == 'quit':
        break
        
    result = understand_payment(command)
    print(f"🧠 {result['message']}")
    
    if result['action'] != 'unknown':
        simulate_blockchain(result)
        print("🎉 Payment flow complete!")

print("\n✨ Hackathon project ready!")
print("📖 Project Info: See README.md for hackathon details!")
