from fuzzywuzzy import fuzz
import json
import os

class KnowledgeQA:
    def __init__(self):
        self.kb_path = "knowledge.json"
        self.knowledge_base = {}
        self.match_threshold = 60
        self.load_kb()

    def load_kb(self):
        # 加载本地知识库文件
        if os.path.exists(self.kb_path):
            with open(self.kb_path, "r", encoding="utf-8") as f:
                self.knowledge_base = json.load(f)
        else:
            # 初始化默认知识库
            self.knowledge_base = {
                "什么是人工智能": "人工智能是利用计算机模拟、延伸和扩展人类智能的技术科学，包含机器学习、自然语言处理、计算机视觉等分支。",
                "机器学习和深度学习的区别": "深度学习属于机器学习子集；传统机器学习依赖人工特征提取，深度学习可自动提取深层特征，需要大量数据与算力。",
                "什么是神经网络": "神经网络是模仿人脑神经元结构设计的数学模型，由输入层、隐藏层、输出层构成，用于拟合复杂数据规律。",
                "CNN卷积神经网络作用": "CNN主要用于计算机视觉，通过卷积核提取图像纹理、边缘、轮廓特征，广泛用于图像分类、目标检测。",
                "NLP自然语言处理能干什么": "实现分词、情感分析、机器翻译、智能问答、文本摘要、聊天机器人等文本相关任务。",
                "什么是数据集": "数据集是整理好的样本数据集合，分为训练集、验证集、测试集，是训练AI模型的基础。",
                "过拟合是什么意思": "模型在训练集效果极好，在新测试数据上效果很差，记住了训练样本噪声而非通用规律。",
                "如何防止过拟合": "增加数据、正则化、Dropout、早停、简化网络结构等方法。",
                "强化学习原理": "智能体与环境交互，通过奖励值不断调整策略，最大化长期累积奖励，如AI下棋、自动驾驶。",
                "Python常用AI框架": "TensorFlow、PyTorch、Scikit-learn、OpenCV、Hugging Face Transformers。"
            }
            self.save_kb()

    def save_kb(self):
        # 保存知识库到json文件
        with open(self.kb_path, "w", encoding="utf-8") as f:
            json.dump(self.knowledge_base, f, ensure_ascii=False, indent=2)

    def find_best_answer(self, user_question):
        best_score = 0
        best_answer = "未找到匹配答案，输入【添加知识】可录入新问答。"
        for std_q, ans in self.knowledge_base.items():
            score = fuzz.partial_ratio(user_question, std_q)
            if score > best_score:
                best_score = score
                best_answer = ans
        if best_score < self.match_threshold:
            return "抱歉，知识库中暂时没有相关问题，换个问题试试，或者输入【添加知识】补充问答！"
        return best_answer

    def add_knowledge(self):
        print("===== 新增知识库问答 =====")
        new_q = input("请输入标准问题：").strip()
        new_a = input("请输入对应回答：").strip()
        if new_q and new_a:
            self.knowledge_base[new_q] = new_a
            self.save_kb()
            print("✅ 添加成功！已自动保存到知识库文件")
        else:
            print("❌ 问题和回答不能为空！")

    def run_robot(self):
        print("=" * 50)
        print("      AI智能知识库问答机器人（课程设计完整版）")
        print("输入【退出】结束对话，输入【添加知识】新增问答")
        print("=" * 50)
        while True:
            user_input = input("\n你：").strip()
            if not user_input:
                continue
            if user_input == "退出":
                print("机器人：感谢使用，再见！")
                break
            if user_input == "添加知识":
                self.add_knowledge()
                continue
            reply = self.find_best_answer(user_input)
            print(f"机器人：{reply}")


if __name__ == "__main__":
    robot = KnowledgeQA()
    robot.run_robot()
