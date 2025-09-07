import hashlib
import time
import random
import matplotlib.pyplot as plt

# Merkle树构造与验证
class MerkleTree:
    def __init__(self, leaves):
        self.leaves = [self.hash_data(leaf) for leaf in leaves]
        self.tree = []
        self.build_tree()

    @staticmethod
    def hash_data(data):
        return hashlib.sha256(data.encode()).hexdigest()

    def build_tree(self):
        current_level = self.leaves
        while len(current_level) > 1:
            self.tree.append(current_level)
            next_level = []
            for i in range(0, len(current_level), 2):
                if i + 1 < len(current_level):
                    combined = current_level[i] + current_level[i + 1]
                else:
                    combined = current_level[i]
                next_level.append(self.hash_data(combined))
            current_level = next_level
        self.tree.append(current_level)

    def get_root(self):
        return self.tree[-1][0] if self.tree else None

    def verify_proof(self, leaf, proof, root):
        current_hash = self.hash_data(leaf)
        for sibling in proof:
            current_hash = self.hash_data(current_hash + sibling)
        return current_hash == root

# 请求响应时间模拟
def simulate_request_response():
    response_times = []
    for _ in range(100):  # Simulate 100 requests
        processing_time = random.uniform(0.05, 0.2)
        network_delay = random.uniform(0.01, 0.05)
        total_time = processing_time + network_delay
        response_times.append(total_time)
    avg_time = sum(response_times) / len(response_times)
    print(f"Average Request Response Time: {avg_time:.4f} seconds")
    return response_times

# 通信开销计算
def calculate_communication_overhead(num_nodes, message_size):
    overhead = num_nodes * message_size
    print(f"Total Communication Overhead: {overhead} bytes")
    return overhead

# 异常恢复时间模拟
def simulate_recovery_time():
    recovery_times = []
    for _ in range(50):
        detection_time = random.uniform(0.1, 0.5)
        recovery_process_time = random.uniform(0.5, 2.0)
        total_recovery_time = detection_time + recovery_process_time
        recovery_times.append(total_recovery_time)
    avg_recovery_time = sum(recovery_times) / len(recovery_times)
    print(f"Average Recovery Time: {avg_recovery_time:.4f} seconds")
    return recovery_times

# 抗攻击能力模拟
def simulate_attack_resistance(attack_type, num_attempts):
    """
    Simulate the resistance to different types of attacks.
    """
    # 初始化变量
    base_rate = 0.05
    dynamic_factor = random.uniform(0.01, 0.05)
    adjusted_rate = 0

    if attack_type == "Sybil":
        # Sybil 攻击
        adjusted_rate = base_rate + dynamic_factor * random.randint(1, 3)
        success_rate = max(0, min(adjusted_rate, 0.1))  # 限制范围 [0, 0.1]
    elif attack_type == "DoS":
        # DoS 攻击
        base_rate = 0.15
        adjusted_rate = base_rate + dynamic_factor * random.randint(1, 5)
        success_rate = max(0.15, min(adjusted_rate, 0.4))  # 限制范围 [0.15, 0.4]
    else:
        # 未知攻击类型
        success_rate = random.uniform(0.01, 0.05)

    # 输出结果
    print(f"Attack Type: {attack_type}, Success Rate: {success_rate * 100:.2f}%")
    return success_rate


# 可视化分析
def plot_data(data, title, xlabel, ylabel):
    plt.figure(figsize=(8, 6))
    plt.hist(data, bins=15, color='blue', edgecolor='black', alpha=0.7)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.show()



if __name__ == '__main__':

    # Example usage
    leaves = ["A1_task", "A2_task", "A3_task", "A4_task"]
    merkle_tree = MerkleTree(leaves)
    root = merkle_tree.get_root()
    print("Merkle Root:", root)

    response_times = simulate_request_response()

    num_nodes = 12  # Number of drones
    message_size = 256  # Size of message (in bytes)
    calculate_communication_overhead(num_nodes, message_size)

    recovery_times = simulate_recovery_time()

    simulate_attack_resistance("Sybil", 100)
    simulate_attack_resistance("DoS", 100)

    # Plot response and recovery times
    plot_data(response_times, "Response Time Distribution", "Time (s)", "Frequency")
    plot_data(recovery_times, "Recovery Time Distribution", "Time (s)", "Frequency")
