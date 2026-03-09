Predefined label properties for profiles.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbAlignStnLabelsDlgTemplate>]\
    [Autodesk.Civil.DatabaseServices.StylesBaseLabelSetItem](BaseLabelSetItem.md)\
      Autodesk.Civil.DatabaseServices.StylesProfileLabelSetItem\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class ProfileLabelSetItem : BaseLabelSetItem
```

#### VB

```
Public Class ProfileLabelSetItem
	Inherits BaseLabelSetItem
```

#### C++

```
public ref class ProfileLabelSetItem : public BaseLabelSetItem
```

The ProfileLabelSetItem type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [DimensionAnchorOption](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9a3a857d-f784-8a5c-208f-8bbfbd0a4cb4.htm) | Gets or Sets enumeration value that specifies the location of the anchor used to position dimension lines for certain profile view labels. |
|  | [DimensionAnchorValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5859c60b-56a6-213f-ad8c-ea1ea8e028cb.htm) | Gets or Sets the dimension line anchor value to apply using the Dim Anchor Opt. |
|  | [Increment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/33757606-5aa1-8cb4-fb98-2de6b55a430c.htm) | Gets or Sets the increment at which to insert major and minor station labels. |
|  | [LabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bec484d5-bbb6-5fe0-3c09-aacb4e194efc.htm) | Gets or Sets the label style object id in the current label set item.  (Inherited from [BaseLabelSetItem](BaseLabelSetItem.md)) |
|  | [LabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/808aa0db-ba44-5075-ddf9-f05521cac93b.htm) | Gets or Sets the label style name in the current label set item.  (Inherited from [BaseLabelSetItem](BaseLabelSetItem.md)) |
|  | [LabelStyleType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/545a6522-ce6c-541a-dbd9-e0cc7366a192.htm) | Gets the label type in the current label set item.  (Inherited from [BaseLabelSetItem](BaseLabelSetItem.md)) |
|  | [StaggerLabel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c3935b1-68bc-f664-1b9b-0ea22ca6b7e1.htm) | Gets or Sets an enumeration value that specifies the grade break label stagger type. |
|  | [StaggerLineHeight1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fa8c5f55-958b-a8c0-73f5-26f4a4ad2c69.htm) | Gets or Sets the first stagger line height for grade break labels only. |
|  | [StaggerLineHeight2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e3fbe758-91cc-6b81-d538-b6a28591257a.htm) | Gets or Sets the second stagger line height for grade break labels only. |
|  | [Weeding](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ce3fb302-7507-4695-19e1-c976700ea981.htm) | Gets or Sets the label exclusion distance for grade break labels only. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetLabeledAlignmentGeometryPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a8af7bf3-c3ef-846a-5f80-d2749db1b534.htm) | Gets the geometry points from the current profile label set item. |
|  | [SetLabeledAlignmentGeometryPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1f291926-374a-b474-d0f0-72e6365a7a80.htm) | Sets the geometry points for the current profile label set item. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
