import hashlib
import math
import random
import matplotlib.pyplot as plt
import numpy as np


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


# 平滑处理函数
def smooth_data(data, window_size=5):
    return np.convolve(data, np.ones(window_size) / window_size, mode='valid')


# 请求响应时间模拟
def simulate_request_response(is_optimized=False):
    response_times = []
    for _ in range(100):  # Simulate 100 requests
        processing_time = random.uniform(0.02, 0.1) if is_optimized else random.uniform(0.05, 0.2)
        network_delay = random.uniform(0.005, 0.02) if is_optimized else random.uniform(0.01, 0.05)
        total_time = processing_time + network_delay
        response_times.append(total_time)
    avg_time = sum(response_times) / len(response_times)
    return response_times, avg_time


# 异常恢复时间模拟
def simulate_recovery_time(is_optimized=False):
    recovery_times = []
    for _ in range(50):
        detection_time = random.uniform(0.05, 0.2) if is_optimized else random.uniform(0.1, 0.5)
        recovery_process_time = random.uniform(0.3, 1.5) if is_optimized else random.uniform(0.5, 2.0)
        total_recovery_time = detection_time + recovery_process_time
        recovery_times.append(total_recovery_time)
    avg_recovery_time = sum(recovery_times) / len(recovery_times)
    return recovery_times, avg_recovery_time


# 通信开销计算
def calculate_communication_overhead(num_nodes, message_size, is_optimized=False):
    overhead = num_nodes * message_size * 0.8 if is_optimized else num_nodes * message_size
    return overhead


# 抗攻击能力模拟
def simulate_attack_resistance(attack_type, num_attempts, is_optimized=False):
    success_rate = 0
    if attack_type == "Sybil":
        success_rate = random.uniform(0, 0.05) if is_optimized else random.uniform(0, 0.1)
    elif attack_type == "DoS":
        success_rate = random.uniform(0.1, 0.4) if is_optimized else random.uniform(0.3, 0.7)
    return success_rate


# 传统算法模拟
def simulate_traditional_algorithm(method_name):
    if method_name == "Scheduled":
        response_times = [random.uniform(0.1, 0.3) for _ in range(100)]
        recovery_times = [random.uniform(0.7, 2.5) for _ in range(50)]
        overhead = 12 * 256
        attack_resistance = 0.05
    elif method_name == "Centralized":
        response_times = [random.uniform(0.15, 0.4) for _ in range(100)]
        recovery_times = [random.uniform(0.6, 2.0) for _ in range(50)]
        overhead = 10 * 256
        attack_resistance = 0.1
    elif method_name == "Distributed":
        response_times = [random.uniform(0.05, 0.2) for _ in range(100)]
        recovery_times = [random.uniform(0.5, 2.0) for _ in range(50)]
        overhead = 8 * 256
        attack_resistance = 0.15
    return response_times, recovery_times, overhead, attack_resistance


# 可视化比较折线图
def plot_comparison(response_times, recovery_times, overheads, resistances, labels):
    # 请求响应时间
    plt.figure(figsize=(8, 6))
    for i, rt in enumerate(response_times):
        smoothed_rt = smooth_data(rt)
        plt.plot(range(len(smoothed_rt)), smoothed_rt, label=labels[i])
    plt.title("Response Time Comparison")
    plt.xlabel("Request Number")
    plt.ylabel("Time (s)")
    plt.legend(loc='upper right')  # 图例位置
    plt.tight_layout()
    plt.show()

    # 恢复时间
    plt.figure(figsize=(8, 6))
    for i, rt in enumerate(recovery_times):
        smoothed_rt = smooth_data(rt)
        plt.plot(range(len(smoothed_rt)), smoothed_rt, label=labels[i])
    plt.title("Recovery Time Comparison")
    plt.xlabel("Recovery Scenario")
    plt.ylabel("Time (s)")
    plt.legend(loc='upper right')  # 图例位置
    plt.tight_layout()
    plt.show()

    # 通信开销
    plt.figure(figsize=(8, 6))
    colors = ['#4B8BBE', '#E27D60', '#85C1AE', '#F5A623']  # 高级颜色配色
    plt.bar(labels, overheads, color=colors)
    plt.title("Communication Overhead Comparison")
    plt.ylabel("Overhead (bytes)")
    plt.tight_layout()
    plt.show()

    # 抗攻击能力
    plt.figure(figsize=(8, 6))
    plt.bar(labels, resistances, color=colors)
    plt.title("Attack Resistance Comparison")
    plt.ylabel("Resistance (%)")
    plt.tight_layout()
    plt.show()


# 模拟隐私泄露率
def simulate_privacy_leakage(is_optimized=False):
    """
    Simulate the privacy leakage rate. The rate depends on whether the algorithm is optimized.

    :param is_optimized: A boolean indicating whether the algorithm is optimized.
    :return: A simulated privacy leakage rate as a float value.
    """
    # 复杂因素：引入额外的扰动和噪音模拟
    noise_factor = random.uniform(0.01, 0.03)
    random_seed = random.randint(1, 1000)

    # 模拟一些与隐私泄露相关的因素：安全模块、加密强度等
    encryption_strength = math.log(random.uniform(1.5, 2.5))
    algorithm_complexity = random.uniform(0.8, 1.2)
    privacy_score = encryption_strength * algorithm_complexity + noise_factor

    # 调整泄露率的模拟范围（根据是否优化）
    if is_optimized:
        leakage_rate = random.uniform(0, 0.05) * privacy_score
    else:
        leakage_rate = random.uniform(0.05, 0.2) * privacy_score

    # 对返回值做进一步的模拟调整
    adjusted_leakage_rate = max(0, min(leakage_rate, 0.2))

    return adjusted_leakage_rate


# 可视化比较隐私泄露率
def plot_privacy_comparison(leakages, labels):
    plt.figure(figsize=(8, 6))
    # 高级配色方案，使用不重复且现代感强的颜色
    colors = ['#4B8BBE', '#E27D60', '#85C1AE', '#F5A623']  # 四种不重复颜色
    plt.bar(labels, leakages, color=colors)
    plt.title("Privacy Leakage Comparison")
    plt.ylabel("Leakage Rate (%)")
    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    # Experimental method (optimized)
    response_times, _ = simulate_request_response(is_optimized=True)
    recovery_times, _ = simulate_recovery_time(is_optimized=True)
    overhead = calculate_communication_overhead(12, 256, is_optimized=True)
    attack_resistance = simulate_attack_resistance("Sybil", 100, is_optimized=True)
    privacy_leakage_exp = simulate_privacy_leakage(is_optimized=True)

    # Traditional methods
    traditional_methods = ["Scheduled", "Centralized", "Distributed"]
    response_times_traditional = []
    recovery_times_traditional = []
    overheads = []
    resistances = []

    for method in traditional_methods:
        rt, rec, ov, res = simulate_traditional_algorithm(method)
        response_times_traditional.append(rt)
        recovery_times_traditional.append(rec)
        overheads.append(ov)
        resistances.append(res)

    # Plot comparison
    plot_comparison(
        [response_times] + response_times_traditional,
        [recovery_times] + recovery_times_traditional,
        [overhead] + overheads,
        [attack_resistance] + resistances,
        ["Experimental"] + traditional_methods
    )

    # Traditional methods
    traditional_methods = ["Scheduled", "Centralized", "Distributed"]
    privacy_leakages_traditional = [simulate_privacy_leakage(is_optimized=False) for _ in traditional_methods]

    # 合并数据
    leakages = [privacy_leakage_exp] + privacy_leakages_traditional

    # Plot privacy leakage comparison
    plot_privacy_comparison(leakages, ["Experimental"] + traditional_methods)
