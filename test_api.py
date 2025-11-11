"""
测试脚本 - 用于测试智能菜谱调整 Agent API
"""
import requests
import json

# API 基础 URL
BASE_URL = "http://localhost:8000"

def test_root():
    """测试根路径"""
    print("\n" + "="*50)
    print("测试 1: 根路径 (GET /)")
    print("="*50)
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"状态码: {response.status_code}")
        print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"错误: {e}")
        return False

def test_health():
    """测试健康检查"""
    print("\n" + "="*50)
    print("测试 2: 健康检查 (GET /health)")
    print("="*50)
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"状态码: {response.status_code}")
        print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"错误: {e}")
        return False

def test_adjust_recipe():
    """测试菜谱调整接口"""
    print("\n" + "="*50)
    print("测试 3: 菜谱调整 (POST /adjust_recipe)")
    print("="*50)
    
    # 测试数据
    test_data = {
        "original_recipe": """红烧肉
食材：
- 五花肉 500g
- 生抽 2勺
- 老抽 1勺
- 冰糖 30g
- 料酒 1勺
- 姜片 3片
- 葱段 2根
- 盐 适量

步骤：
1. 五花肉切块，冷水下锅焯水去腥
2. 热锅下油，放入冰糖炒糖色
3. 加入肉块翻炒上色
4. 加入生抽、老抽、料酒、姜片、葱段
5. 加入适量水，小火炖煮40分钟
6. 最后加盐调味，大火收汁即可""",
        "modification_request": "请减少盐分，并增加一些蔬菜，比如胡萝卜和土豆"
    }
    
    try:
        print("发送请求...")
        print(f"原始菜谱: {test_data['original_recipe'][:50]}...")
        print(f"调整要求: {test_data['modification_request']}")
        
        response = requests.post(
            f"{BASE_URL}/adjust_recipe",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"\n状态码: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("\n✅ 成功！调整后的菜谱：")
            print("-" * 50)
            print(result.get("adjusted_recipe", ""))
            print("-" * 50)
            return True
        else:
            print(f"❌ 失败！错误信息: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

def test_validation():
    """测试输入验证"""
    print("\n" + "="*50)
    print("测试 4: 输入验证 (空值测试)")
    print("="*50)
    
    # 测试空菜谱
    test_cases = [
        {
            "name": "空菜谱",
            "data": {
                "original_recipe": "",
                "modification_request": "减少盐分"
            }
        },
        {
            "name": "空调整要求",
            "data": {
                "original_recipe": "红烧肉\n食材：五花肉500g",
                "modification_request": ""
            }
        }
    ]
    
    all_passed = True
    for test_case in test_cases:
        print(f"\n测试: {test_case['name']}")
        try:
            response = requests.post(
                f"{BASE_URL}/adjust_recipe",
                json=test_case['data'],
                headers={"Content-Type": "application/json"}
            )
            if response.status_code == 400:
                print(f"✅ 正确返回 400 错误: {response.json().get('detail', '')}")
            else:
                print(f"❌ 期望 400，实际得到 {response.status_code}")
                all_passed = False
        except Exception as e:
            print(f"❌ 错误: {e}")
            all_passed = False
    
    return all_passed

if __name__ == "__main__":
    print("\n" + "🚀 开始测试智能菜谱调整 Agent API" + "\n")
    
    results = []
    
    # 运行所有测试
    results.append(("根路径测试", test_root()))
    results.append(("健康检查测试", test_health()))
    results.append(("菜谱调整测试", test_adjust_recipe()))
    results.append(("输入验证测试", test_validation()))
    
    # 打印测试总结
    print("\n" + "="*50)
    print("📊 测试总结")
    print("="*50)
    for name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{name}: {status}")
    
    total = len(results)
    passed = sum(1 for _, result in results if result)
    print(f"\n总计: {passed}/{total} 测试通过")
    
    if passed == total:
        print("\n🎉 所有测试通过！")
    else:
        print("\n⚠️  部分测试失败，请检查服务是否正常运行")

