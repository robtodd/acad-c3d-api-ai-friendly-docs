Defines column width and value properties for table style objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbScheduleTableStyle>]\
    Autodesk.Civil.DatabaseServices.StylesColumnStyle\
      [Autodesk.Civil.DatabaseServices.StylesSegmentColumnStyle](SegmentColumnStyle.md)\
      [Autodesk.Civil.DatabaseServices.StylesStructureColumnStyle](StructureColumnStyle.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class ColumnStyle : [T:Autodesk.Civil.CivilWrapper<AeccDbScheduleTableStyle>]
```

#### VB

```
Public Class ColumnStyle
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbScheduleTableStyle>]
```

#### C++

```
public ref class ColumnStyle : public [T:Autodesk.Civil.CivilWrapper<AeccDbScheduleTableStyle>]
```

The ColumnStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ColumnWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8cc4b0c0-850a-49d5-02d1-bb755f5938b2.htm) | Gets or sets the column width of the column style, 0 represents auto width. |
|  | [ContentJustification](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b6474f99-aae9-95a4-c201-ae67a28fff43.htm) | Gets or sets the Content Justification of column style. |
|  | [ContentString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1e7e2023-8d28-0f06-555d-1d41ffe48a65.htm) | Gets the display content of column style, this property is usable for most table columns, but for alignment segment table, please use GetContentString() and specified type. |
|  | [ContentStringFormatted](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c66b985f-6f36-947d-5122-a8458f59bb5d.htm) | Gets or sets the content of column style with MText format string, this property is usable for most table columns, but for alignment segment table, please use GetContentString() and specified type. |
|  | [HeaderJustification](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ee5c7e0-5776-faed-c3da-ccc16abfdb0a.htm) | Gets or sets the Header Justification of column style |
|  | [HeaderString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/26063585-51b0-bf8e-fba2-b9a183d4ca09.htm) | Gets or sets the display header string of the column style. |
|  | [HeaderStringFormatted](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a1e16d2a-0c45-c74b-e173-2490adbec654.htm) | Gets or sets the header of the column style with MText format string. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
