import pandas as pd
import os

def check_files():
    """检查文件是否存在"""
    print("=== 文件检查 ===")
    
    files = {
        '班表.xlsx': False,
        '盘点品牌.xlsx': False
    }
    
    for file_name in files:
        if os.path.exists(file_name):
            files[file_name] = True
            print(f"✅ {file_name} - 存在")
        else:
            print(f"❌ {file_name} - 不存在")
    
    return files

def create_sample_files():
    """创建示例文件"""
    print("\n=== 创建示例文件 ===")
    
    # 创建简单的班表示例
    schedule_data = []
    groups = ['第1组', '第2组', '第3组']
    
    for group in groups:
        for i in range(3):
            schedule_data.append({
                '组别': group,
                '姓名': f'{group}人员{i+1}',
                '工号': f'100{len(schedule_data)+1}',
                '1月5日': 'A',
                '1月6日': 'B', 
                '1月7日': 'A',
                '1月8日': '休',
                '1月9日': 'A'
            })
    
    schedule_df = pd.DataFrame(schedule_data)
    
    # 创建品牌示例
    brand_data = [
        {'品牌名称': 'Chanel香奈儿', '品牌代码': '030031', '数量': 49050},
        {'品牌名称': 'Estee Lauder雅诗兰黛', '品牌代码': '030025', '数量': 45995},
        {'品牌名称': 'Lancome兰蔻', '品牌代码': '030017', '数量': 47559},
        {'品牌名称': 'YSL圣罗兰', '品牌代码': '030037', '数量': 42057},
        {'品牌名称': 'MAC魅可', '品牌代码': '030185', '数量': 28196}
    ]
    
    brand_df = pd.DataFrame(brand_data)
    
    # 保存文件
    try:
        schedule_df.to_excel('班表.xlsx', index=False)
        brand_df.to_excel('盘点品牌.xlsx', index=False)
        print("✅ 示例文件创建成功！")
        return True
    except Exception as e:
        print(f"❌ 文件创建失败: {e}")
        return False

def simple_assignment():
    """简单的分配逻辑"""
    print("\n=== 开始简单分配 ===")
    
    try:
        # 读取数据
        schedule_df = pd.read_excel('班表.xlsx')
        brand_df = pd.read_excel('盘点品牌.xlsx')
        
        print(f"班表数据: {len(schedule_df)} 行")
        print(f"品牌数据: {len(brand_df)} 行")
        
        # 简单的分配逻辑
        dates = ['1月5日', '1月6日', '1月7日']
        results = []
        
        for i, date in enumerate(dates):
            # 简单的人员分配
            personnel = schedule_df[schedule_df[date] == 'A']['姓名'].tolist()[:2]
            
            # 简单的品牌分配
            brands = brand_df['品牌名称'].tolist()[i*2:(i+1)*2]
            
            results.append({
                '日期': date,
                '盘点人员': '、'.join(personnel),
                '分配品牌': '、'.join(brands),
                '人员数量': len(personnel),
                '品牌数量': len(brands)
            })
        
        # 保存结果
        result_df = pd.DataFrame(results)
        result_df.to_excel('简单分配结果.xlsx', index=False)
        
        print("✅ 分配完成！")
        print("\n分配结果:")
        print(result_df)
        
        return True
        
    except Exception as e:
        print(f"❌ 分配过程出错: {e}")
        return False

def main():
    """主函数"""
    print("=== 简单盘点分配系统 ===\n")
    
    # 检查文件
    files = check_files()
    
    # 如果文件不存在，创建示例文件
    if not all(files.values()):
        print("\n缺少必要文件，创建示例文件中...")
        if not create_sample_files():
            return
    
    # 执行分配
    if simple_assignment():
        print("\n🎉 程序运行成功！")
        print("生成的分配结果保存在 '简单分配结果.xlsx'")
    else:
        print("\n💥 程序运行失败，请检查错误信息")

if __name__ == "__main__":
    main()