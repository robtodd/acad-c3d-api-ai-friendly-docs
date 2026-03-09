Specifies the advance column style obtained from the Parcel Segment table style or Alignment Segment table style.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbScheduleTableStyle>]\
    [Autodesk.Civil.DatabaseServices.StylesColumnStyle](ColumnStyle.md)\
      Autodesk.Civil.DatabaseServices.StylesSegmentColumnStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SegmentColumnStyle : ColumnStyle
```

#### VB

```
Public NotInheritable Class SegmentColumnStyle
	Inherits ColumnStyle
```

#### C++

```
public ref class SegmentColumnStyle sealed : public ColumnStyle
```

The SegmentColumnStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ColumnWidth](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8cc4b0c0-850a-49d5-02d1-bb755f5938b2.htm) | Gets or sets the column width of the column style, 0 represents auto width.  (Inherited from [ColumnStyle](ColumnStyle.md)) |
|  | [ContentJustification](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b6474f99-aae9-95a4-c201-ae67a28fff43.htm) | Gets or sets the Content Justification of column style.  (Inherited from [ColumnStyle](ColumnStyle.md)) |
|  | [ContentString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1e7e2023-8d28-0f06-555d-1d41ffe48a65.htm) | Gets the display content of column style, this property is usable for most table columns, but for alignment segment table, please use GetContentString() and specified type.  (Inherited from [ColumnStyle](ColumnStyle.md)) |
|  | [ContentStringFormatted](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c66b985f-6f36-947d-5122-a8458f59bb5d.htm) | Gets or sets the content of column style with MText format string, this property is usable for most table columns, but for alignment segment table, please use GetContentString() and specified type.  (Inherited from [ColumnStyle](ColumnStyle.md)) |
|  | [HeaderJustification](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8ee5c7e0-5776-faed-c3da-ccc16abfdb0a.htm) | Gets or sets the Header Justification of column style  (Inherited from [ColumnStyle](ColumnStyle.md)) |
|  | [HeaderString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/26063585-51b0-bf8e-fba2-b9a183d4ca09.htm) | Gets or sets the display header string of the column style.  (Inherited from [ColumnStyle](ColumnStyle.md)) |
|  | [HeaderStringFormatted](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a1e16d2a-0c45-c74b-e173-2490adbec654.htm) | Gets or sets the header of the column style with MText format string.  (Inherited from [ColumnStyle](ColumnStyle.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetContentString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/080d294a-f072-27aa-4f26-a56fd7a28058.htm) | Gets the specified display content of segment column style. |
|  | [GetContentStringFormatted](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/75f9c0f6-f798-1d7d-392c-37a089178a48.htm) | Gets the specified content of segment column style with MText string. |
|  | [SetContentString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1d89d987-087d-fefa-91e4-0d41a5967399.htm) | **Obsolete.**  Sets the specified display content of segment column style. |
|  | [SetContentStringFormatted](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c09c8dfe-5b23-61d0-1278-983a530cb841.htm) | Sets the specified content of segment column style with MText string. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
