Used to control the visual style of an Assembly object.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesAssemblyStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class AssemblyStyle : StyleBase
```

#### VB

```
Public NotInheritable Class AssemblyStyle
	Inherits StyleBase
```

#### C++

```
public ref class AssemblyStyle sealed : public StyleBase
```

The AssemblyStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [MarkerStyleAtAssemblyOriginId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/45784bb8-b7fc-a806-8d0b-c4ae49dd3bf5.htm) | Gets the ID of the marker style at the Assembly origin. |
|  | [MarkerStyleAtMainBaselineId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ce5d1d08-6ad1-bd98-80a1-7e364803c580.htm) | Gets the ID of the marker style at the Assembly main baseline. |
|  | [MarkerStyleAtMainBaselineOriginId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/545a2549-dd8a-7af7-6d66-6d1e537f3edc.htm) | Gets the ID of the marker style at the Assembly main baseline origin. |
|  | [MarkerStyleAtOffsetBaselineId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6e2ee3e0-a349-a006-a175-a81f490d00f3.htm) | Gets the ID of the marker style at the Assembly offset baseline. |
|  | [MarkerStyleAtOffsetBaselineOriginId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/733afdf3-9666-f70a-49e7-19bdfd87eb1e.htm) | Gets the ID of the marker style at the Assembly offset baseline origin. |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/749e5f0e-40db-f1c4-3cc9-4c884e1e2869.htm) | Gets the DisplayStyle object that specifies the corridor model display components. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c8687ab8-e722-d830-adee-52fcd5ea0cfa.htm) | Gets the DisplayStyle object that specifies the corridor plan display components. |

## Example

####

```
 1// Add a new assembly style to the document:
 2ObjectId objId = doc.Styles.AssemblyStyles.Add("Style1");
 3AssemblyStyle oAssemblyStyle = ts.GetObject(objId, OpenMode.ForWrite) as AssemblyStyle;
 4objId = oAssemblyStyle.MarkerStyleAtMainBaselineId;
 5MarkerStyle oMarker = ts.GetObject(objId, OpenMode.ForWrite) as MarkerStyle;
 6oMarker.CustomMarkerStyle = CustomMarkerType.CustomMarkerX;
 7oMarker.MarkerDisplayStylePlan.Color = Color.FromColorIndex(ColorMethod.ByAci, 10); // red
 8oMarker.MarkerDisplayStylePlan.Visible = true;
 9
10ts.Commit();
```

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
