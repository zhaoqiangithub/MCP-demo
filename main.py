from mcp.server import FastMCP
import src.mcp_demo.tools as tools

mcp = FastMCP("host into mcp")
mcp.add_tool(tools.get_system_info)

def main() -> None:
    # 调用run方法启动mcp服务
    mcp.run("stdio")  # 标准输入输出格式，市面上大部分都使用这种。缺点 mcp server和agent只能在一个服务器上
    # 还有"sse"，可以部署在不同服务器上，优点是mcp server和agent可以分开部署，缺点是 还有处理验证授权，等比较麻烦
    print("Hello From ai-mcp")

if __name__ == "__main__":
    main()