Used to control the visual style of a roadway link (Link) object.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                [Autodesk.Civil.DatabaseServices.StylesSubassemblySubentityStyle](SubassemblySubentityStyle.md)\
                  Autodesk.Civil.DatabaseServices.StylesLinkStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class LinkStyle : SubassemblySubentityStyle
```

#### VB

```
Public NotInheritable Class LinkStyle
	Inherits SubassemblySubentityStyle
```

#### C++

```
public ref class LinkStyle sealed : public SubassemblySubentityStyle
```

The LinkStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [LinkDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f2133e17-465d-5092-86f8-79c3c49c5ebf.htm) | **Obsolete.**  Gets the DisplayStyle that specifies such Model display styles as color, linetype, plotstyle, etc. |
|  | [LinkDisplayStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6a95378f-3394-30d7-c3a7-e35706b9c9b0.htm) | **Obsolete.**  Gets the DisplayStyle that specifies such Plan display styles as color, linetype, plotstyle, etc. |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [StyleType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/989f1ee7-7e46-c153-b7d4-c57514b5af82.htm) | (Overrides [SubassemblySubentityStyleStyleType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ee129300-c83f-60cf-189e-f9f77ee59fc1.htm)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a4af061-4d42-b265-bc96-a8d12faf1735.htm) | Gets the DisplayStyle that specifies such Model display styles as color, linetype, plotstyle, etc. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7fb46800-050f-eace-c072-4f1c6972465a.htm) | Gets the DisplayStyle that specifies such Plan display styles as color, linetype, plotstyle, etc. |
|  | [GetDisplayStyleSection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf6cd3c3-860b-4ef2-4fee-8474a294e584.htm) | Gets the DisplayStyle that specifies such Section display styles as color, linetype, plotstyle, etc. |
|  | [GetLinkDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/56fd02b3-3a46-650d-75f4-9662aba08ae7.htm) | Gets the DisplayStyle that specifies such Model display styles as color, linetype, plotstyle, etc. |
|  | [GetLinkDisplayStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/82b5f3eb-b4b1-53c3-c1f9-44e6acbc399e.htm) | Gets the DisplayStyle that specifies such Plan display styles as color, linetype, plotstyle, etc. |

## Example

####

```
1// Add a new link style to the document:
2objId = doc.Styles.LinkStyles.Add("Style2");
3LinkStyle oLinkStyle = ts.GetObject(objId, OpenMode.ForWrite) as LinkStyle;
4oLinkStyle.LinkDisplayStylePlan.Color = Color.FromColorIndex(ColorMethod.ByAci, 80);
5oLinkStyle.LinkDisplayStylePlan.Visible = true;
6
7ts.Commit();
```

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
