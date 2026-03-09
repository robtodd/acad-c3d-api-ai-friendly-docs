Specifies the advance column style obtained from the Structure table style.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbScheduleTableStyle>]\
    [Autodesk.Civil.DatabaseServices.StylesColumnStyle](ColumnStyle.md)\
      Autodesk.Civil.DatabaseServices.StylesStructureColumnStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class StructureColumnStyle : ColumnStyle
```

#### VB

```
Public NotInheritable Class StructureColumnStyle
	Inherits ColumnStyle
```

#### C++

```
public ref class StructureColumnStyle sealed : public ColumnStyle
```

The StructureColumnStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ColumnWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8cc4b0c0-850a-49d5-02d1-bb755f5938b2.htm) | Gets or sets the column width of the column style, 0 represents auto width.  (Inherited from [ColumnStyle](ColumnStyle.md)) |
|  | [ContentJustification](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b6474f99-aae9-95a4-c201-ae67a28fff43.htm) | Gets or sets the Content Justification of column style.  (Inherited from [ColumnStyle](ColumnStyle.md)) |
|  | [ContentString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1e7e2023-8d28-0f06-555d-1d41ffe48a65.htm) | Gets the display content of column style, this property is usable for most table columns, but for alignment segment table, please use GetContentString() and specified type.  (Inherited from [ColumnStyle](ColumnStyle.md)) |
|  | [ContentStringFormatted](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c66b985f-6f36-947d-5122-a8458f59bb5d.htm) | Gets or sets the content of column style with MText format string, this property is usable for most table columns, but for alignment segment table, please use GetContentString() and specified type.  (Inherited from [ColumnStyle](ColumnStyle.md)) |
|  | [HeaderJustification](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ee5c7e0-5776-faed-c3da-ccc16abfdb0a.htm) | Gets or sets the Header Justification of column style  (Inherited from [ColumnStyle](ColumnStyle.md)) |
|  | [HeaderString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/26063585-51b0-bf8e-fba2-b9a183d4ca09.htm) | Gets or sets the display header string of the column style.  (Inherited from [ColumnStyle](ColumnStyle.md)) |
|  | [HeaderStringFormatted](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a1e16d2a-0c45-c74b-e173-2490adbec654.htm) | Gets or sets the header of the column style with MText format string.  (Inherited from [ColumnStyle](ColumnStyle.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetComponents](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d1c24cef-3b58-88df-8c62-8f08c4493514.htm) | Gets the table cell components from the structure column style. |
|  | [SetComponents](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/88f1df73-b88d-f145-03e3-e1a6e92eb4ce.htm) | Sets the table cell components to the structure column style. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
