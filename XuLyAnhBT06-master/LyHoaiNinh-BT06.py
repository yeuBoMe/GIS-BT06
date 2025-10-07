import geopandas as gpd
import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Inches

pop_df = gpd.read_file('addresses_population.shp')

fig, ax = plt.subplots(1, 1, figsize=(12, 12))
pop_df.plot(
    column='pop18',
    cmap='OrRd',
    legend=True,
    legend_kwds={'label': "Dân số 2018", 'orientation': "vertical"},
    ax=ax,
    edgecolor='black'
)
ax.set_title("Bản đồ dân số", fontsize=16)
ax.axis('off')

# Ghi tên các địa điểm lên bản đồ
for idx, row in pop_df.iterrows():
    if row['geometry'].geom_type == 'Point':
        x, y = row['geometry'].x, row['geometry'].y
    else:  # Polygon: lấy centroid
        x, y = row['geometry'].centroid.x, row['geometry'].centroid.y
    ax.text(x, y, str(row['addr']), fontsize=8, ha='center', va='center')

jpg_file = 'Population_Map.jpg'
plt.savefig(jpg_file, dpi=300)
plt.show()

doc = Document()
doc.add_heading("Bản đồ dân số", level=1)
doc.add_paragraph("Hình dưới đây thể hiện dân số theo địa chỉ và tên địa điểm.")
doc.add_picture(jpg_file, width=Inches(6))
docx_file = 'NguyenHoangThanhTung-BT06.docx'
doc.save(docx_file)

print(f"Hoàn tất! File docx được lưu tại: {docx_file}")
