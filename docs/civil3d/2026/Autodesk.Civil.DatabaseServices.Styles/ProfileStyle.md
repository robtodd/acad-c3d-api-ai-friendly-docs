The profile style wrapper class.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesProfileStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class ProfileStyle : StyleBase
```

#### VB

```
Public NotInheritable Class ProfileStyle
	Inherits StyleBase
```

#### C++

```
public ref class ProfileStyle sealed : public StyleBase
```

The ProfileStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ArrowHeadOption](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3ad41a11-6799-f7d5-6a5a-392c375eb526.htm) | Gets the profile arrow head option. |
|  | [BeginPointMarkerStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f7eca21d-d85e-fbb3-93e6-4f6a8c83774e.htm) | Gets or sets the marker style object id for 'Begin point' on the profile. |
|  | [Chain3DDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d0856ffc-4454-ab62-d078-518190f11215.htm) | **Obsolete.**  Gets the AeccDisplayStyle for 3D chain display style in model view orientation. |
|  | [ChainTessellationDistance3D](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b52ac10-47bb-79d3-24a6-49b3a1ba5ca4.htm) | Gets or sets the curve tessellation distance used for 3D chain visualization. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [EndPointMarkerStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/34353804-9b64-a425-fad1-171049dcb800.htm) | Gets or sets the marker style object id for 'End point' on the profile |
|  | [HighPointMarkerStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a8ce6748-d419-7560-1723-823aac86ae5a.htm) | Gets or sets the marker style object id for 'High Point' on the profile |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [LowPointMarkerStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/108953ec-e4cd-a062-b5dc-73bbbe46f776.htm) | Gets or sets the marker style object id for 'Low Point' on the profile |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [ProfileMarkerDisplayStyleSection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9b0785b8-1dd6-8e22-6ce4-bd8f9a25439d.htm) | **Obsolete.**  Gets the AeccDisplayStyle for marker display style in section view orientation. |
|  | [ProfileMarkerSectionViewMarkerStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fc34109f-e44f-6e9d-1721-1596f9084629.htm) | Gets or sets the marker style object id for 'Section View' on the profile |
|  | [ThroughPointMarkerStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fcef5624-ed14-43dc-d7e7-ace4e1c5448b.htm) | Gets or sets the marker style object id for 'Through points' on the profile. |
|  | [VCompoundCurveIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/38826fa9-a7d5-4fcd-db3c-4f127a4bbba9.htm) | Gets or sets the marker style object id for 'Point of Vertical Compound Curve Intersection' on the profile |
|  | [VCurveTangentIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5b586aa6-9afc-dedb-abe3-480ed97bf64c.htm) | Gets or sets the marker style object id for 'Point of Curve Tangent intersection' on the profile |
|  | [VIntersectionPointMarkerStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b2a8bc50-d611-b686-f42e-e0207b84366c.htm) | Gets or sets the marker style object id for 'Point of Vertical Intersection' on the profile. |
|  | [VReverseCurveIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e66ff5f1-152b-6d64-3a55-f88774dc8308.htm) | Gets or sets the marker style object id for 'Point of Reverse Curve Intersection' on the profile |
|  | [VTangentCurveIntersectPointMarkerStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0ea7fb1c-c650-cdee-0711-6cc159a58994.htm) | Gets or sets the marker style object id for 'Point of Vertical Tangent Curve Intersection' on the profile |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetChain3DDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14bdd647-3acf-52ee-c5fd-a35cd53d8569.htm) | Gets the AeccDisplayStyle for 3D chain display style in model view orientation. |
|  | [GetDisplayStyleProfile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/260bb947-ff64-a372-50f7-8325a2b0531e.htm) | Gets the DisplayStyle object that specifies profile display properties for the Profile component. |
|  | [GetProfileMarkerDisplayStyleSection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae741eae-93ce-926d-fca2-8f5631562d5b.htm) | Gets the AeccDisplayStyle for marker display style in section view orientation. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
